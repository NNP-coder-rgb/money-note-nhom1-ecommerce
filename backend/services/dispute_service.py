# Kiemthu-Dinh Minh
"""
services/dispute_service.py — Xử lý nghiệp vụ Phòng Trọng Tài Khiếu Nại 3 Bên (Disputes & Arbitration)
Task T41 & T43: Khiếu nại 48h & Trọng tài phán quyết giải ngân Escrow (Chu Đình Minh)
"""

import random
import string
from typing import List, Optional, Tuple
from datetime import datetime, timezone
from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException, status

from models.dispute import Dispute, DisputeEvidence, DisputeMessage
from models.order import Order
from schemas.dispute import DisputeCreate, DisputeMessageCreate, DisputeResolveRequest


def generate_dispute_code() -> str:
    now_str = datetime.now().strftime("%Y%m%d")
    suffix = "".join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f"DSP-{now_str}-{suffix}"


class DisputeService:
    @staticmethod
    def get_by_id(db: Session, dispute_id: int) -> Optional[Dispute]:
        return db.query(Dispute).filter(Dispute.id == dispute_id).first()

    @staticmethod
    def get_by_code(db: Session, code: str) -> Optional[Dispute]:
        return db.query(Dispute).filter(Dispute.dispute_code == code).first()

    @staticmethod
    def get_detail(
        db: Session,
        identifier: str,
        user_id: Optional[int] = None,
        role: Optional[str] = None
    ) -> Optional[Dispute]:
        if identifier.isdigit():
            dispute = db.query(Dispute).filter(Dispute.id == int(identifier)).first()
        else:
            dispute = db.query(Dispute).filter(Dispute.dispute_code == identifier).first()

        # [Task T43 - Chu Đình Minh] Chỉ người liên quan (hoặc Admin) mới có quyền xem chi tiết vụ việc
        if dispute and user_id and role != "admin":
            if user_id not in (dispute.buyer_id, dispute.seller_id, dispute.arbitrator_admin_id):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Bạn không có quyền truy cập hồ sơ khiếu nại này (chỉ người mua, người bán hoặc admin liên quan)."
                )
        return dispute

    @staticmethod
    def list_disputes(
        db: Session,
        user_id: Optional[int] = None,
        role: Optional[str] = None,
        status_filter: Optional[str] = None,
        skip: int = 0,
        limit: int = 50
    ) -> Tuple[List[Dispute], int]:
        q = db.query(Dispute)
        if user_id:
            if role == "buyer":
                q = q.filter(Dispute.buyer_id == user_id)
            elif role == "seller":
                q = q.filter(Dispute.seller_id == user_id)
            elif role == "admin":
                q = q.filter(or_(Dispute.arbitrator_admin_id == user_id, Dispute.arbitrator_admin_id == None))
            else:
                q = q.filter(or_(Dispute.buyer_id == user_id, Dispute.seller_id == user_id))

        if status_filter:
            q = q.filter(Dispute.status == status_filter)

        total = q.count()
        disputes = q.order_by(Dispute.created_at.desc()).offset(skip).limit(limit).all()
        return disputes, total

    @staticmethod
    def create_dispute(db: Session, buyer_id: int, data: DisputeCreate) -> Dispute:
        order = db.query(Order).filter(Order.id == data.order_id).first()
        if not order:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy đơn hàng cần khiếu nại")

        if order.buyer_id != buyer_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Bạn không phải người mua của đơn hàng này")

        # [Task T43 - Chu Đình Minh] 1. Kiểm tra trạng thái: chỉ được khiếu nại khi tiền đang được giữ trong Escrow
        valid_holding_statuses = ("paid", "processing", "shipping", "delivered")
        if order.status not in valid_holding_statuses:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Chỉ có thể khiếu nại đơn hàng khi tiền đang được tạm giữ trong Escrow (Trạng thái hiện tại: {order.status})"
            )

        # [Task T43 - Chu Đình Minh] 2. Kiểm tra giới hạn 48 giờ kể từ lúc tạo đơn / giao hàng
        ref_time = order.created_at or datetime.now()
        now = datetime.now()
        ref_naive = ref_time.replace(tzinfo=None) if hasattr(ref_time, "tzinfo") and ref_time.tzinfo else ref_time
        elapsed_hours = (now - ref_naive).total_seconds() / 3600
        if elapsed_hours > 48.0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Đã quá thời hạn 48 giờ khiếu nại theo quy định bảo vệ quyền lợi người mua ({elapsed_hours:.1f} giờ trôi qua)."
            )

        # Kiểm tra xem đơn hàng đã từng mở khiếu nại chưa
        existing = db.query(Dispute).filter(Dispute.order_id == data.order_id).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Đơn hàng này đã có vụ khiếu nại đang xử lý ({existing.dispute_code})"
            )

        # Lấy seller_id từ kiện hàng hoặc đơn hàng
        seller_id = order.parcels[0].seller_id if order.parcels else 1

        dispute = Dispute(
            dispute_code=generate_dispute_code(),
            order_id=data.order_id,
            buyer_id=buyer_id,
            seller_id=seller_id,
            reason=data.reason,
            description=data.description,
            requested_refund=data.requested_refund,
            status="in_arbitration",
            created_at=datetime.now()
        )
        db.add(dispute)
        db.commit()
        db.refresh(dispute)

        # Thêm các bằng chứng nếu có
        for url in data.evidence_urls:
            evidence = DisputeEvidence(
                dispute_id=dispute.id,
                uploaded_by_user_id=buyer_id,
                media_url=url,
                media_type="video" if url.endswith((".mp4", ".mov", ".mkv")) else "image",
                title=f"Bằng chứng mở hộp do người mua cung cấp",
                file_size_kb=1024
            )
            db.add(evidence)

        # Thêm tin nhắn khởi tạo phiên trọng tài
        sys_msg = DisputeMessage(
            dispute_id=dispute.id,
            sender_id=buyer_id,
            sender_role="system",
            message_text=f"Phòng trọng tài 3 bên đã được kích hoạt cho vụ việc {dispute.dispute_code}. Hệ thống đã đóng băng số tiền thanh toán của đơn hàng để bảo vệ quyền lợi đôi bên.",
            created_at=datetime.now()
        )
        db.add(sys_msg)

        buyer_initial_msg = DisputeMessage(
            dispute_id=dispute.id,
            sender_id=buyer_id,
            sender_role="buyer",
            message_text=f"[Lý do: {data.reason}] {data.description}",
            created_at=datetime.now()
        )
        db.add(buyer_initial_msg)

        # Cập nhật trạng thái đơn hàng sang dispute
        order.status = "disputed"
        db.commit()
        db.refresh(dispute)
        return dispute

    @staticmethod
    def send_message(
        db: Session,
        dispute_id: int,
        sender_id: int,
        sender_role: str,
        data: DisputeMessageCreate
    ) -> DisputeMessage:
        dispute = db.query(Dispute).filter(Dispute.id == dispute_id).first()
        if not dispute:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy phòng trọng tài")

        if dispute.status in ("resolved", "closed"):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Vụ việc đã được phán quyết, không thể gửi thêm tin nhắn")

        # [Task T43 - Chu Đình Minh] Chỉ các bên liên quan mới có quyền gửi tin nhắn đối chất
        if sender_role != "admin" and sender_id not in (dispute.buyer_id, dispute.seller_id, dispute.arbitrator_admin_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Chỉ người mua, người bán hoặc trọng tài viên phụ trách vụ việc mới có quyền gửi tin nhắn."
            )

        msg = DisputeMessage(
            dispute_id=dispute.id,
            sender_id=sender_id,
            sender_role=sender_role,
            message_text=data.message_text,
            attachment_url=data.attachment_url or "",
            created_at=datetime.now()
        )
        db.add(msg)
        db.commit()
        db.refresh(msg)
        return msg

    @staticmethod
    def add_evidence(
        db: Session,
        dispute_id: int,
        user_id: int,
        media_url: str,
        media_type: str = "image",
        title: str = "Bằng chứng bổ sung"
    ) -> DisputeEvidence:
        dispute = db.query(Dispute).filter(Dispute.id == dispute_id).first()
        if not dispute:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy vụ khiếu nại")

        evidence = DisputeEvidence(
            dispute_id=dispute.id,
            uploaded_by_user_id=user_id,
            media_url=media_url,
            media_type=media_type,
            title=title
        )
        db.add(evidence)
        db.commit()
        db.refresh(evidence)
        return evidence

    @staticmethod
    def resolve_dispute(
        db: Session,
        dispute_id: int,
        admin_id: int,
        data: DisputeResolveRequest
    ) -> Dispute:
        dispute = db.query(Dispute).filter(Dispute.id == dispute_id).first()
        if not dispute:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy vụ khiếu nại")

        dispute.status = "resolved"
        dispute.solution_code = data.solution_code
        dispute.approved_refund = data.approved_refund
        dispute.admin_decision_summary = data.admin_decision_summary
        dispute.arbitrator_admin_id = admin_id
        dispute.resolved_at = datetime.now()

        # Thêm tin nhắn phán quyết của Admin
        decision_label = {
            "full_refund": "Hoàn tiền 100% cho người mua",
            "partial_refund": f"Hoàn tiền một phần ({data.approved_refund:,} VNĐ)",
            "reject_claim": "Bác bỏ khiếu nại, giải ngân cho người bán"
        }.get(data.solution_code, data.solution_code)

        sys_msg = DisputeMessage(
            dispute_id=dispute.id,
            sender_id=admin_id,
            sender_role="admin",
            message_text=f"⚖️ PHÁN QUYẾT TRỌNG TÀI VIÊN: {decision_label}. Nội dung: {data.admin_decision_summary}",
            created_at=datetime.now()
        )
        db.add(sys_msg)

        # Cập nhật trạng thái đơn hàng
        if dispute.order:
            dispute.order.status = "refunded" if "refund" in data.solution_code else "completed"

        # [Task T43 - Chu Đình Minh] Cập nhật số dư ví ký quỹ Escrow và ghi sổ cái 24/7 theo phán quyết
        from services.escrow_service import escrow_service
        order_total = 0
        if dispute.order and dispute.order.total_amount:
            order_total = dispute.order.total_amount
        else:
            order_total = dispute.requested_refund or 0

        escrow_service.resolve_dispute_escrow(
            db=db,
            seller_id=dispute.seller_id,
            buyer_id=dispute.buyer_id,
            order_id=dispute.order_id,
            solution_code=data.solution_code,
            approved_refund=data.approved_refund,
            order_total=order_total,
            admin_id=admin_id
        )

        db.commit()
        db.refresh(dispute)
        return dispute


dispute_service = DisputeService()
