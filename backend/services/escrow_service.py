# Kiemthu-Dinh Minh
"""
services/escrow_service.py — Nghiệp vụ Ví Ký Quỹ Escrow & Sổ Cái 24/7
Task T41 & T43: Ký quỹ escrow, Trọng tài tranh chấp & Phán quyết giải ngân (Chu Đình Minh)
"""

import uuid
from typing import List, Optional, Tuple
from datetime import datetime, timezone
from sqlalchemy.orm import Session

from models.escrow import EscrowWallet, EscrowTransaction
from models.order import Order


class EscrowService:
    @staticmethod
    def get_or_create_wallet(db: Session, user_id: int, for_update: bool = False) -> EscrowWallet:
        q = db.query(EscrowWallet).filter(EscrowWallet.user_id == user_id)
        if for_update and db.bind and db.bind.dialect.name != "sqlite":
            q = q.with_for_update()
        wallet = q.first()
        if not wallet:
            wallet = EscrowWallet(
                user_id=user_id,
                available_balance=0,
                locked_balance=0,
                total_withdrawn=0
            )
            db.add(wallet)
            db.commit()
            db.refresh(wallet)
        return wallet

    @staticmethod
    def get_wallet(db: Session, user_id: int) -> EscrowWallet:
        return EscrowService.get_or_create_wallet(db, user_id)

    @staticmethod
    def hold_order_funds(db: Session, seller_id: int, order_id: int, amount: int) -> EscrowTransaction:
        wallet = EscrowService.get_or_create_wallet(db, seller_id, for_update=True)
        wallet.locked_balance += amount

        tx_code = f"TX-HOLD-{uuid.uuid4().hex[:8].upper()}"
        tx = EscrowTransaction(
            wallet_id=wallet.id,
            order_id=order_id,
            transaction_code=tx_code,
            transaction_type="hold_order",
            amount=amount,
            balance_after=wallet.available_balance + wallet.locked_balance,
            memo=f"Tạm giữ tiền thanh toán đơn hàng #{order_id} trong Escrow",
            status="completed"
        )
        db.add(tx)
        db.commit()
        db.refresh(tx)
        return tx

    @staticmethod
    def release_payout(db: Session, seller_id: int, order_id: int, amount: int) -> EscrowTransaction:
        wallet = EscrowService.get_or_create_wallet(db, seller_id, for_update=True)
        if wallet.locked_balance >= amount:
            wallet.locked_balance -= amount
        wallet.available_balance += amount

        tx_code = f"TX-PAY-{uuid.uuid4().hex[:8].upper()}"
        tx = EscrowTransaction(
            wallet_id=wallet.id,
            order_id=order_id,
            transaction_code=tx_code,
            transaction_type="release_payout",
            amount=amount,
            balance_after=wallet.available_balance,
            memo=f"Giải ngân doanh thu hoàn tất đơn hàng #{order_id} vào số dư khả dụng",
            status="completed"
        )
        db.add(tx)
        db.commit()
        db.refresh(tx)
        return tx

    @staticmethod
    def request_withdrawal(db: Session, user_id: int, amount: int, bank_account_id: int, note: str = "") -> EscrowTransaction:
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0")
        wallet = EscrowService.get_or_create_wallet(db, user_id, for_update=True)
        if wallet.available_balance < amount:
            raise ValueError("Số dư khả dụng không đủ để thực hiện rút tiền")

        wallet.available_balance -= amount
        wallet.total_withdrawn += amount

        tx_code = f"TX-WDR-{uuid.uuid4().hex[:8].upper()}"
        tx = EscrowTransaction(
            wallet_id=wallet.id,
            transaction_code=tx_code,
            transaction_type="withdrawal",
            amount=-amount,
            balance_after=wallet.available_balance,
            memo=f"Rút tiền về tài khoản ngân hàng liên kết #{bank_account_id}. {note}",
            status="completed"
        )
        db.add(tx)
        db.commit()
        db.refresh(tx)
        return tx

    @staticmethod
    def resolve_dispute_escrow(
        db: Session,
        seller_id: int,
        buyer_id: int,
        order_id: int,
        solution_code: str,
        approved_refund: int,
        order_total: int,
        admin_id: int
    ) -> List[EscrowTransaction]:
        """
        [Task T43 - Chu Đình Minh]
        Cập nhật ví ký quỹ và ghi sổ cái khi có phán quyết trọng tài:
        - full_refund: Hoàn toàn bộ tiền (order_total) cho người mua, trừ locked_balance người bán.
        - partial_refund: Hoàn approved_refund cho người mua, giải ngân phần còn lại cho người bán.
        - reject_claim: Bác bỏ khiếu nại, giải ngân 100% order_total cho người bán.
        """
        seller_wallet = EscrowService.get_or_create_wallet(db, seller_id, for_update=True)
        buyer_wallet = EscrowService.get_or_create_wallet(db, buyer_id, for_update=True)
        transactions = []

        if solution_code == "full_refund":
            refund_amt = approved_refund if approved_refund > 0 else order_total
            if seller_wallet.locked_balance >= refund_amt:
                seller_wallet.locked_balance -= refund_amt
            else:
                seller_wallet.locked_balance = 0

            buyer_wallet.available_balance += refund_amt

            tx_code_buyer = f"TX-RFD-{uuid.uuid4().hex[:8].upper()}"
            tx_buyer = EscrowTransaction(
                wallet_id=buyer_wallet.id,
                order_id=order_id,
                transaction_code=tx_code_buyer,
                transaction_type="refund",
                amount=refund_amt,
                balance_after=buyer_wallet.available_balance,
                memo=f"Hoàn tiền 100% khiếu nại đơn hàng #{order_id} theo phán quyết trọng tài Admin #{admin_id}",
                status="completed"
            )
            db.add(tx_buyer)
            transactions.append(tx_buyer)

            tx_code_seller = f"TX-DED-{uuid.uuid4().hex[:8].upper()}"
            tx_seller = EscrowTransaction(
                wallet_id=seller_wallet.id,
                order_id=order_id,
                transaction_code=tx_code_seller,
                transaction_type="dispute_deduction",
                amount=-refund_amt,
                balance_after=seller_wallet.available_balance + seller_wallet.locked_balance,
                memo=f"Trừ tiền tạm giữ đơn hàng #{order_id} do hoàn tiền khiếu nại",
                status="completed"
            )
            db.add(tx_seller)
            transactions.append(tx_seller)

        elif solution_code == "partial_refund":
            refund_amt = min(approved_refund, order_total)
            payout_amt = max(0, order_total - refund_amt)

            if seller_wallet.locked_balance >= order_total:
                seller_wallet.locked_balance -= order_total
            else:
                seller_wallet.locked_balance = 0

            buyer_wallet.available_balance += refund_amt
            seller_wallet.available_balance += payout_amt

            tx_code_buyer = f"TX-RFD-{uuid.uuid4().hex[:8].upper()}"
            tx_buyer = EscrowTransaction(
                wallet_id=buyer_wallet.id,
                order_id=order_id,
                transaction_code=tx_code_buyer,
                transaction_type="refund",
                amount=refund_amt,
                balance_after=buyer_wallet.available_balance,
                memo=f"Hoàn một phần ({refund_amt:,} VND) đơn hàng #{order_id} theo phán quyết trọng tài",
                status="completed"
            )
            db.add(tx_buyer)
            transactions.append(tx_buyer)

            tx_code_seller = f"TX-PAY-{uuid.uuid4().hex[:8].upper()}"
            tx_seller = EscrowTransaction(
                wallet_id=seller_wallet.id,
                order_id=order_id,
                transaction_code=tx_code_seller,
                transaction_type="release_payout",
                amount=payout_amt,
                balance_after=seller_wallet.available_balance,
                memo=f"Giải ngân phần tiền còn lại ({payout_amt:,} VND) đơn hàng #{order_id} sau hòa giải",
                status="completed"
            )
            db.add(tx_seller)
            transactions.append(tx_seller)

        elif solution_code == "reject_claim":
            payout_tx = EscrowService.release_payout(db, seller_id, order_id, order_total)
            transactions.append(payout_tx)

        db.commit()
        for t in transactions:
            db.refresh(t)
        return transactions


escrow_service = EscrowService()
