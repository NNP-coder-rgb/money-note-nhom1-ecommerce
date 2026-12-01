"""
test_auth.py — Kiểm thử tự động Phân hệ Xác thực, Đăng ký, Đăng nhập & Bảo mật JWT
"""

import uuid
import pytest
from core.database import SessionLocal
from fastapi import HTTPException, Request, Response
from core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token,
    get_current_user,
    get_optional_current_user,
)
from services.auth_service import auth_service
from schemas.user import UserCreate, UserLogin
from routers.auth_router import login, register, logout, get_current_user_profile


@pytest.fixture
def db():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


def test_password_hashing_and_verification():
    """Kiểm thử thuật toán băm mật khẩu Bcrypt và xác thực mật khẩu."""
    pwd = "SecurePassword2026!"
    hashed = hash_password(pwd)
    assert hashed.startswith("$2b$")
    assert verify_password(pwd, hashed) is True
    assert verify_password("WrongPassword", hashed) is False


def test_jwt_token_lifecycle():
    """Kiểm thử chu kỳ tạo, ký số và giải mã JWT Access Token."""
    data = {"sub": "99", "role": "buyer", "email": "test@hybrid.vn"}
    token = create_access_token(data)
    assert token is not None

    decoded = decode_access_token(token)
    assert decoded is not None
    assert decoded["sub"] == "99"
    assert decoded["role"] == "buyer"
    assert decoded["email"] == "test@hybrid.vn"
    assert "exp" in decoded


def test_register_new_user_success(db):
    """Kiểm thử đăng ký tài khoản người dùng mới thành công."""
    unique_suffix = uuid.uuid4().hex[:6]
    user_in = UserCreate(
        email=f"tester_{unique_suffix}@hybrid.vn",
        phone=f"09{unique_suffix}88"[:10],
        full_name="Tester Tự Động",
        username=f"tester_{unique_suffix}",
        password="TestPassword123@",
        role="buyer"
    )
    user = auth_service.create_user(db, user_in=user_in)
    assert user.id is not None
    assert user.email == user_in.email
    assert user.password_hash.startswith("$2b$")


def test_authenticate_success(db):
    """Xác thực tài khoản admin thành công với mật khẩu đúng."""
    user = auth_service.authenticate(db, "admin@hybridstore.vn", "admin123456")
    assert user is not None
    assert user.role == "admin"


def test_authenticate_wrong_password_fails(db):
    """Đăng nhập sai mật khẩu phải trả về None."""
    user = auth_service.authenticate(db, "admin@hybridstore.vn", "SaiMatKhau123")
    assert user is None


def test_dev_backdoor_password_rejected(db):
    """Mật khẩu backdoor '123456' hoặc 'password123' phải bị từ chối tuyệt đối."""
    user = auth_service.authenticate(db, "admin@hybridstore.vn", "123456")
    assert user is None

    user2 = auth_service.authenticate(db, "admin@hybridstore.vn", "password123")
    assert user2 is None


def test_router_login_endpoint(db):
    """Kiểm thử API Endpoint /auth/login trả về JWT token ký số chuẩn."""
    login_in = UserLogin(
        username_or_phone="admin@hybridstore.vn",
        password="admin123456"
    )
    res = login(login_in=login_in, db=db)
    assert res.success is True
    assert "access_token" in res.data
    token = res.data["access_token"]
    decoded = decode_access_token(token)
    assert decoded["role"] == "admin"


def test_router_get_profile_unauthorized(db):
    """Truy vấn hồ sơ cá nhân khi không truyền token hoặc user_id phải ném lỗi 401."""
    with pytest.raises(HTTPException) as exc:
        get_current_user_profile(user_id=None, current_user=None, db=db)
    assert exc.value.status_code == 401


def _build_mock_request(scheme: str = "http", cookie_header: str = "") -> Request:
    headers = []
    if scheme == "https":
        headers.append((b"x-forwarded-proto", b"https"))
    if cookie_header:
        headers.append((b"cookie", cookie_header.encode("latin-1")))
    scope = {
        "type": "http",
        "scheme": scheme,
        "server": ("money-note-nhom1-ecommerce.onrender.com", 443 if scheme == "https" else 80),
        "method": "GET",
        "path": "/api/v1/auth/me",
        "headers": headers,
        "query_string": b"",
    }
    return Request(scope)


def _extract_cookie_from_response(response: Response, cookie_name: str) -> str:
    for header_val in response.headers.getlist("set-cookie"):
        prefix = f"{cookie_name}="
        if header_val.startswith(prefix):
            return header_val.split(";", 1)[0][len(prefix):]
    return ""


def test_cookie_auth_on_login_and_logout(db):
    """Đăng nhập phải cấp HttpOnly Cookie hybrid_access_token và tự động duy trì phiên trên /auth/me."""
    req = _build_mock_request(scheme="https")
    resp = Response()
    login_in = UserLogin(
        username_or_phone="admin@hybridstore.vn",
        password="admin123456"
    )
    login_res = login(login_in=login_in, request=req, response=resp, db=db)
    assert login_res.success is True

    set_cookies = resp.headers.getlist("set-cookie")
    assert any("hybrid_access_token=" in c for c in set_cookies)
    cookie_header = next(c for c in set_cookies if "hybrid_access_token=" in c).lower()
    assert "httponly" in cookie_header
    assert "samesite=lax" in cookie_header
    assert "secure" in cookie_header

    token_val = _extract_cookie_from_response(resp, "hybrid_access_token")
    assert len(token_val) > 20

    # Gửi lại Request chỉ có Cookie (không có Authorization header) -> Tự động xác thực user
    auth_req = _build_mock_request(cookie_header=f"hybrid_access_token={token_val}")
    current_user = get_current_user(request=auth_req, token=None, db=db)
    assert current_user.email == "admin@hybridstore.vn"

    profile_res = get_current_user_profile(
        user_id=None,
        current_user=get_optional_current_user(request=auth_req, token=None, db=db),
        db=db
    )
    assert profile_res.success is True
    assert profile_res.data.email == "admin@hybridstore.vn"

    # Đăng xuất -> Xóa HttpOnly Cookie
    logout_resp = Response()
    logout_res = logout(request=req, response=logout_resp)
    assert logout_res.success is True
    deleted_cookies = [c.lower() for c in logout_resp.headers.getlist("set-cookie")]
    assert any("hybrid_access_token=" in c and "max-age=0" in c for c in deleted_cookies)


def test_cookie_auth_on_register(db):
    """Đăng ký tài khoản mới cũng phải cấp HttpOnly Cookie để người dùng vào lại không cần đăng nhập."""
    unique_suffix = uuid.uuid4().hex[:6]
    reg_email = f"cookie_reg_{unique_suffix}@hybrid.vn"
    req = _build_mock_request(scheme="http")
    resp = Response()
    user_in = UserCreate(
        email=reg_email,
        phone=f"09{int(unique_suffix, 16) % 100000000:08d}",
        full_name="Cookie Register User",
        username=f"cookie_reg_{unique_suffix}",
        password="TestPassword123@",
        role="buyer"
    )
    reg_res = register(user_in=user_in, request=req, response=resp, db=db)
    assert reg_res.success is True

    token_val = _extract_cookie_from_response(resp, "hybrid_access_token")
    assert len(token_val) > 20

    auth_req = _build_mock_request(cookie_header=f"hybrid_access_token={token_val}")
    current_user = get_current_user(request=auth_req, token=None, db=db)
    assert current_user.email == reg_email
