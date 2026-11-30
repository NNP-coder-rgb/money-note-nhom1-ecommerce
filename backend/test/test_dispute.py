# Kiemthu-Dinh Minh
"""
test_dispute.py — Unit Tests cho Task T43: Khiếu Nại 48h & Trọng Tài Phán Quyết Escrow
Tác giả: Chu Đình Minh
"""

from datetime import datetime, timedelta
import uuid
import pytest
from fastapi import HTTPException
from core.database import SessionLocal
from models.user import User
from models.order import Order, OrderParcel
from models.dispute import Dispute, DisputeMessage
from models.escrow import EscrowWallet, EscrowTransaction
from services.dispute_service import dispute_service
from services.escrow_service import escrow_service
from schemas.dispute import DisputeCreate, DisputeMessageCreate, DisputeResolveRequest


@pytest.fixture
def db():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


def _create_mock_order(db, buyer_id: int, seller_id: int, status="paid", hours_ago=2, amount=1000000) -> Order:
    code = f"ORD-{uuid.uuid4().hex[:8].upper()}"
    order = Order(
        order_code=code,
        buyer_id=buyer_id,
        subtotal=amount,
        shipping_fee=0,
        discount_amount=0,
        total_amount=amount,
        payment_method="ESCROW",
        payment_status="paid" if status != "pending_payment" else "unpaid",
        recipient_name="Nguyen Van A",
        recipient_phone="0912345678",
        shipping_address="123 Duong Le Loi, Q1, TP.HCM",
        status=status,
        created_at=datetime.now() - timedelta(hours=hours_ago)
    )
    db.add(order)
    db.commit()
    db.refresh(order)

    parcel = OrderParcel(
        order_id=order.id,
        seller_id=seller_id,
        parcel_code=f"PAR-{uuid.uuid4().hex[:6].upper()}",
        tracking_code=f"GHN-{uuid.uuid4().hex[:8].upper()}",
        status="delivered" if status == "delivered" else "processing",
        shipping_fee=0
    )
    db.add(parcel)
    db.commit()
    db.refresh(order)
    return order


def test_create_dispute_within_48h_stops_clock(db):
    """
    Tiêu chí chấp nhận 1: Khiếu nại trong vòng 48h khi tiền đang giữ;
    Khi tranh chấp mở, trạng thái đơn chuyển sang 'disputed' (đồng hồ 48h tự giải ngân dừng lại).
    """
    buyer = db.query(User).filter(User.role == "buyer").first()
    seller = db.query(User).filter(User.role == "seller").first()
    assert buyer is not None and seller is not None

    order = _create_mock_order(db, buyer.id, seller.id, status="paid", hours_ago=12, amount=1500000)

    dispute_in = DisputeCreate(
        order_id=order.id,
        reason="Hàng sai mô tả",
        description="Điện thoại bị nứt màn hình không đúng như mô tả Like New 99%",
        requested_refund=1500000,
        evidence_urls=["https://example.com/evidence_photo.jpg"]
    )

    dispute = dispute_service.create_dispute(db, buyer_id=buyer.id, data=dispute_in)
    assert dispute is not None
    assert dispute.status == "in_arbitration"
    assert dispute.order_id == order.id

    # Đơn hàng phải chuyển sang 'disputed' (đồng hồ 48h dừng)
    db.refresh(order)
    assert order.status == "disputed"


def test_create_dispute_after_48h_rejected(db):
    """
    Đơn hàng đã quá 48h phải bị từ chối mở khiếu nại.
    """
    buyer = db.query(User).filter(User.role == "buyer").first()
    seller = db.query(User).filter(User.role == "seller").first()

    order = _create_mock_order(db, buyer.id, seller.id, status="delivered", hours_ago=52, amount=800000)

    dispute_in = DisputeCreate(
        order_id=order.id,
        reason="Hàng lỗi sau 52h",
        description="Yêu cầu khiếu nại đơn hàng nhưng đã quá 48 giờ",
        requested_refund=800000
    )

    with pytest.raises(HTTPException) as exc:
        dispute_service.create_dispute(db, buyer_id=buyer.id, data=dispute_in)
    assert exc.value.status_code == 400
    assert "quá thời hạn 48 giờ" in exc.value.detail


def test_create_dispute_unpaid_order_rejected(db):
    """
    Đơn hàng chưa thanh toán (tiền chưa vào Escrow) không được mở khiếu nại.
    """
    buyer = db.query(User).filter(User.role == "buyer").first()
    seller = db.query(User).filter(User.role == "seller").first()

    order = _create_mock_order(db, buyer.id, seller.id, status="pending_payment", hours_ago=1, amount=500000)

    dispute_in = DisputeCreate(
        order_id=order.id,
        reason="Chưa thanh toán đã đòi khiếu nại",
        description="Kiểm tra chặn khiếu nại khi tiền chưa vào Escrow",
        requested_refund=500000
    )

    with pytest.raises(HTTPException) as exc:
        dispute_service.create_dispute(db, buyer_id=buyer.id, data=dispute_in)
    assert exc.value.status_code == 400
    assert "tạm giữ" in exc.value.detail


def test_dispute_chat_authorization(db):
    """
    Chỉ người mua, người bán hoặc trọng tài viên mới được gửi tin nhắn trong phòng tranh chấp.
    Người ngoài gửi tin nhắn phải bị từ chối 403 Forbidden.
    """
    buyer = db.query(User).filter(User.role == "buyer").first()
    seller = db.query(User).filter(User.role == "seller").first()

    order = _create_mock_order(db, buyer.id, seller.id, status="paid", hours_ago=2, amount=600000)

    dispute_in = DisputeCreate(
        order_id=order.id,
        reason="Cần đối chất 3 bên",
        description="Mô tả khiếu nại để thử nghiệm chat 3 bên",
        requested_refund=600000
    )
    dispute = dispute_service.create_dispute(db, buyer_id=buyer.id, data=dispute_in)

    # 1. Người mua gửi tin nhắn -> Thành công
    msg_buyer = dispute_service.send_message(
        db,
        dispute_id=dispute.id,
        sender_id=buyer.id,
        sender_role="buyer",
        data=DisputeMessageCreate(message_text="Tôi yêu cầu đổi hàng hoặc hoàn tiền")
    )
    assert msg_buyer.message_text == "Tôi yêu cầu đổi hàng hoặc hoàn tiền"

    # 2. Người ngoài (outsider ID 99999) gửi tin nhắn -> 403 Forbidden
    with pytest.raises(HTTPException) as exc:
        dispute_service.send_message(
            db,
            dispute_id=dispute.id,
            sender_id=99999,
            sender_role="buyer",
            data=DisputeMessageCreate(message_text="Tin nhắn từ kẻ lạ")
        )
    assert exc.value.status_code == 403


def test_resolve_dispute_full_refund_escrow_ledger(db):
    """
    Phán quyết trọng tài 'full_refund':
    - Tiền hoàn 100% về ví người mua (available_balance tăng)
    - Ví người bán giảm locked_balance
    - Ghi nhận bản ghi giao dịch sổ cái (escrow_transactions)
    - Trạng thái đơn hàng chuyển sang 'refunded'
    """
    buyer = db.query(User).filter(User.role == "buyer").first()
    seller = db.query(User).filter(User.role == "seller").first()
    admin = db.query(User).filter(User.role == "admin").first() or buyer

    # Giả lập tạm giữ tiền bán hàng 1,000,000 VND
    order = _create_mock_order(db, buyer.id, seller.id, status="paid", hours_ago=5, amount=1000000)

    # Ký quỹ tạm giữ trong ví seller
    escrow_service.hold_order_funds(db, seller_id=seller.id, order_id=order.id, amount=1000000)

    seller_wallet = escrow_service.get_wallet(db, seller.id)
    buyer_wallet = escrow_service.get_wallet(db, buyer.id)
    init_buyer_avail = buyer_wallet.available_balance
    init_seller_locked = seller_wallet.locked_balance

    # Tạo khiếu nại
    dispute = dispute_service.create_dispute(
        db,
        buyer_id=buyer.id,
        data=DisputeCreate(
            order_id=order.id,
            reason="Hàng giả",
            description="Phát hiện hàng nhái, yêu cầu hoàn tiền",
            requested_refund=1000000
        )
    )

    # Trọng tài ra phán quyết hoàn tiền 100%
    resolve_req = DisputeResolveRequest(
        solution_code="full_refund",
        approved_refund=1000000,
        admin_decision_summary="Chấp thuận hoàn tiền 100% do người bán giao hàng không chính hãng."
    )
    resolved = dispute_service.resolve_dispute(db, dispute_id=dispute.id, admin_id=admin.id, data=resolve_req)

    assert resolved.status == "resolved"
    assert resolved.solution_code == "full_refund"

    # Kiểm tra số dư ví khớp nhau
    db.refresh(buyer_wallet)
    db.refresh(seller_wallet)
    assert buyer_wallet.available_balance == init_buyer_avail + 1000000
    assert seller_wallet.locked_balance == init_seller_locked - 1000000

    # Kiểm tra sổ cái escrow_transactions
    tx_refund = db.query(EscrowTransaction).filter(
        EscrowTransaction.wallet_id == buyer_wallet.id,
        EscrowTransaction.order_id == order.id,
        EscrowTransaction.transaction_type == "refund"
    ).first()
    assert tx_refund is not None
    assert tx_refund.amount == 1000000

    # Kiểm tra đơn hàng chuyển thành refunded
    db.refresh(order)
    assert order.status == "refunded"


def test_resolve_dispute_reject_claim_releases_to_seller(db):
    """
    Phán quyết trọng tài 'reject_claim':
    - Bác bỏ khiếu nại, giải ngân 100% doanh thu đơn hàng cho người bán (available_balance tăng)
    - Trạng thái đơn hàng chuyển sang 'completed'
    - Ghi nhận sổ cái giải ngân release_payout
    """
    buyer = db.query(User).filter(User.role == "buyer").first()
    seller = db.query(User).filter(User.role == "seller").first()
    admin = db.query(User).filter(User.role == "admin").first() or buyer

    order = _create_mock_order(db, buyer.id, seller.id, status="paid", hours_ago=6, amount=2000000)
    escrow_service.hold_order_funds(db, seller_id=seller.id, order_id=order.id, amount=2000000)

    seller_wallet = escrow_service.get_wallet(db, seller.id)
    init_seller_avail = seller_wallet.available_balance
    init_seller_locked = seller_wallet.locked_balance

    dispute = dispute_service.create_dispute(
        db,
        buyer_id=buyer.id,
        data=DisputeCreate(
            order_id=order.id,
            reason="Đổi ý không thích",
            description="Không có lỗi nhưng muốn trả hàng",
            requested_refund=2000000
        )
    )

    resolve_req = DisputeResolveRequest(
        solution_code="reject_claim",
        approved_refund=0,
        admin_decision_summary="Bác bỏ khiếu nại: Sản phẩm đúng mô tả, khách hàng đổi ý vô lý."
    )
    resolved = dispute_service.resolve_dispute(db, dispute_id=dispute.id, admin_id=admin.id, data=resolve_req)
    assert resolved.solution_code == "reject_claim"

    db.refresh(seller_wallet)
    assert seller_wallet.available_balance == init_seller_avail + 2000000
    assert seller_wallet.locked_balance == init_seller_locked - 2000000

    db.refresh(order)
    assert order.status == "completed"


def test_order_dispute_alias_endpoint(client, db):
    """
    Kiểm tra endpoint alias POST /orders/{id}/disputes theo đúng chuẩn yêu cầu đề bài.
    """
    buyer = db.query(User).filter(User.role == "buyer").first()
    seller = db.query(User).filter(User.role == "seller").first()

    order = _create_mock_order(db, buyer.id, seller.id, status="paid", hours_ago=3, amount=750000)

    payload = {
        "order_id": order.id,
        "reason": "Hàng bể vỡ do vận chuyển",
        "description": "Bưu tá giao hàng hộp móp méo, sản phẩm bên trong bị nứt vỡ",
        "requested_refund": 750000,
        "evidence_urls": ["https://example.com/broken_box.jpg"]
    }

    response = client.post(f"/api/v1/orders/{order.id}/disputes?buyer_id={buyer.id}", json=payload)
    assert response.status_code == 201
    res_data = response.json()
    assert res_data["success"] is True
    assert res_data["data"]["order_id"] == order.id
    assert res_data["data"]["status"] == "in_arbitration"
