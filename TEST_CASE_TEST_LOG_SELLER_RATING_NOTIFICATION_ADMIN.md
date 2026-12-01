TEST CASE VÀ TEST LOG -- KÊNH NGƯỜI BÁN, ĐÁNH GIÁ, THÔNG BÁO VÀ QUẢN TRỊ
1. Thông tin task
  Trường                              Nội dung
  Loại task                           Kiểm thử

  Tên task                            Test case và test log module: kênh
người bán, đánh giá, thông báo và
quản trị

  Mã task                             TF25910

  Người thực hiện                     Nguyễn Khả Minh Đức

  Phạm vi                             Giao diện (UI) và API
Minh chứng                          File test case, test log, ảnh/video
hoặc link kết quả chạy
Lưu ý về tính trung thực: Tài liệu này là kế hoạch kiểm thử và
biểu mẫu ghi nhận kết quả. Các ca kiểm thử đang ở trạng thái NOT RUN
vì chưa có log chạy thực tế trong phiên làm việc này. Chỉ chuyển sang
PASS hoặc FAIL sau khi thực hiện và quan sát kết quả.

2. Mục tiêu kiểm thử
1. Kiểm tra các chức năng chính của kênh người bán.
2. Kiểm tra tạo, hiển thị và xử lý đánh giá sản phẩm/đơn hàng.
3. Kiểm tra việc tạo và hiển thị thông báo cho người dùng.
4. Kiểm tra chức năng quản trị và quyền truy cập theo vai trò.
5. Kiểm tra cả giao diện lẫn API, ghi lại lỗi có thể tái hiện.
6. Chỉ xác nhận nghiệm thu khi có kết quả chạy và minh chứng tương ứng.
3. Phạm vi và nguyên tắc
3.1. Phạm vi chức năng
  Module                              Nội dung kiểm thử
  Kênh người bán                      Truy cập trang người bán, xem danh
sách đơn, xem chi tiết, cập nhật
trạng thái xử lý/giao hàng, kiểm
tra dữ liệu hiển thị

  Đánh giá                            Xem đánh giá, tạo đánh giá hợp lệ,
kiểm tra dữ liệu thiếu/sai, ngăn
đánh giá không đủ điều kiện hoặc
đánh giá trùng nếu hệ thống có quy
định

  Thông báo                           Xem danh sách, xem trạng thái đã
đọc/chưa đọc, đánh dấu đã đọc, kiểm
tra thông báo theo tài khoản
Quản trị                            Truy cập trang quản trị, xem dữ
liệu tổng quan/danh sách quản lý,
thao tác quản trị được hỗ trợ, kiểm
tra phân quyền
3.2. Nguyên tắc kiểm thử
- Dùng tài khoản và dữ liệu thử nghiệm, không thao tác trên dữ liệu
  thật của khách hàng.
- Xác minh endpoint, phương thức HTTP và schema thực tế trong Swagger
  trước khi gửi request; không mặc định URL API khi chưa đối chiếu.
- Ghi lại request, response, mã HTTP và thời điểm chạy khi kiểm thử
  API.
- Không chạy script seed/reset hoặc thao tác có khả năng xóa dữ liệu
  khi chưa xác nhận môi trường kiểm thử riêng.
- Kiểm tra quyền bằng ít nhất tài khoản người bán, người mua và quản
  trị viên nếu hệ thống có các vai trò này.
- Không đánh dấu PASS chỉ vì giao diện hiển thị đúng; cần kiểm tra dữ
  liệu/API tương ứng khi ca kiểm thử yêu cầu.
4. Chuẩn bị môi trường
  Hạng mục                Cần xác nhận            Trạng thái
  Frontend                Khởi động được giao     NOT CHECKED
diện, xác định URL
local                   

  Backend                 FastAPI khởi động được, NOT CHECKED
truy cập được Swagger   

  Database                Xác nhận đang dùng DB   NOT CHECKED
kiểm thử, không phải dữ
liệu thật               

  Tài khoản               Có tài khoản buyer,     NOT CHECKED
seller và admin hợp lệ  

  Dữ liệu                 Có sản phẩm, đơn hàng   NOT CHECKED
và dữ liệu đánh
giá/thông báo mẫu       
Trình duyệt             Chrome/Edge, kiểm tra   NOT CHECKED
DevTools Console và
Network
Thông tin môi trường cần điền khi chạy:
- Frontend URL:
  ................................................................
- Backend URL:
  ................................................................
- Swagger URL:
  ................................................................
- Database/environment:
  ................................................................
- Trình duyệt và phiên bản:
  ................................................................
- Ngày giờ kiểm thử:
  ................................................................
5. Test case
Quy ước kết quả: - PASS: Kết quả thực tế khớp kết quả mong đợi. -
FAIL: Có sai lệch, cần tạo bug report. - BLOCKED: Không thể chạy do
thiếu môi trường/dữ liệu/quyền. - NOT RUN: Chưa thực hiện.
5.1. Module kênh người bán
  ID            Loại        Bước thực   Dữ liệu     Kết quả mong Trạng thái
hiện        kiểm thử    đợi          
  SELL-UI-01    UI          Đăng nhập   Tài khoản   Trang người  NOT RUN
bằng tài    seller hợp  bán mở đúng,
khoản người lệ          không lỗi
bán, mở                 giao diện;
trang kênh              chỉ hiển thị
người bán               chức năng
phù hợp vai
trò          

  SELL-UI-02    UI          Mở danh     Seller có   Danh sách    NOT RUN
sách đơn    ít nhất 1   hiển thị
hàng của    đơn         đúng đơn
người bán               thuộc người
bán, thông
tin cơ bản
không bị
thiếu        

  SELL-UI-03    UI          Mở chi tiết Mã đơn hợp  Trang chi    NOT RUN
một đơn     lệ thuộc    tiết hiển
hàng        seller      thị đúng mã
đơn, sản
phẩm, số
lượng, tổng
tiền và
trạng thái   

  SELL-UI-04    UI          Thử cập     Đơn ở trạng Trạng thái   NOT RUN
nhật trạng  thái cho    cập nhật
thái đơn    phép chuyển đúng; giao
theo luồng  tiếp        diện phản
được hỗ trợ             ánh dữ liệu
mới sau khi
tải lại      

  SELL-UI-05    UI          Mở trang    Tài khoản   Hiển thị     NOT RUN
khi seller  seller      trạng thái
chưa có đơn không có    rỗng/thông
hàng        đơn         báo phù hợp,
không vỡ
layout       

  SELL-API-01   API         Gọi API lấy Token       Trả HTTP     NOT RUN
danh sách   seller hợp  thành công;
đơn của     lệ          chỉ trả các
seller đã               đơn thuộc
đăng nhập               seller hiện
tại          

  SELL-API-02   API         Gọi API chi ID đơn      Trả đúng dữ  NOT RUN
tiết đơn    thuộc       liệu đơn;
thuộc       seller      không lộ dữ
seller                  liệu không
liên quan    

  SELL-API-03   API         Seller thử  ID đơn      API từ chối  NOT RUN
truy        không thuộc theo thiết
cập/cập     seller hiện kế phân
nhật đơn    tại         quyền
thuộc                   (thường 403
seller khác             hoặc 404);
dữ liệu
không bị
thay đổi     
SELL-API-04   API         Gửi trạng   Payload     API trả lỗi  NOT RUN
thái không  sai/thiếu   validation
hợp lệ hoặc trường      phù hợp;
thiếu                   trạng thái
trường bắt              đơn không bị
buộc                    thay đổi
5.2. Module đánh giá
  ID            Loại        Bước thực   Dữ liệu kiểm    Kết quả mong  Trạng thái
hiện        thử             đợi           
  RATE-UI-01    UI          Mở khu vực  Sản phẩm có     Danh sách     NOT RUN
đánh giá    đánh giá        đánh giá hiển
của sản                     thị đúng nội
phẩm                        dung, số sao
và thông tin
người đánh
giá theo
thiết kế      

  RATE-UI-02    UI          Tạo đánh    Đơn đủ điều     Đánh giá được NOT RUN
giá với dữ  kiện; số sao    gửi thành
liệu hợp lệ hợp lệ; nội     công và hiển
dung hợp lệ     thị đúng sau
khi tải lại   

  RATE-UI-03    UI          Gửi đánh    Bỏ trống số sao Giao diện báo NOT RUN
giá khi                     lỗi hợp lệ,
chưa chọn                   không tạo
số sao                      đánh giá      

  RATE-UI-04    UI          Nhập nội    Nội dung dài    Giao diện     NOT RUN
dung đánh   hơn giới hạn    chặn hoặc
giá vượt                    thông báo rõ
giới hạn                    giới hạn;
(nếu có)                    không gửi dữ
liệu sai      

  RATE-API-01   API         Gửi request Đúng ID sản     API trả kết   NOT RUN
tạo đánh    phẩm/đơn,       quả thành
giá hợp lệ  rating hợp lệ,  công và lưu
nội dung hợp lệ đúng dữ liệu  

  RATE-API-02   API         Gửi rating  Ví dụ rating =  API từ chối   NOT RUN
ngoài miền  0 hoặc 6 nếu    validation;
cho phép    thang 1--5      không lưu
đánh giá      

  RATE-API-03   API         Gửi đánh    Thiếu           API trả lỗi   NOT RUN
giá khi     product/order   validation;
thiếu       ID hoặc rating  không tạo bản
trường bắt  theo schema     ghi
buộc                                      

  RATE-API-04   API         Thử đánh    Tài khoản chưa  API từ chối   NOT RUN
giá bằng    mua/chưa hoàn   nếu nghiệp vụ
tài khoản   tất đơn theo    yêu cầu đơn
không đủ    quy định        hợp lệ; không
điều kiện                   tạo đánh giá
trái phép     
RATE-API-05   API         Gửi đánh    Dữ liệu đánh    API xử lý     NOT RUN
giá trùng   giá đã tồn tại  theo quy tắc
cho cùng                    nghiệp vụ,
đối                         không tạo bản
tượng/đơn                   ghi trùng
(nếu quy                    ngoài ý muốn
định chỉ
cho đánh
giá một
lần)
5.3. Module thông báo
  ID            Loại        Bước thực   Dữ liệu kiểm    Kết quả     Trạng thái
hiện        thử             mong đợi    
  NOTI-UI-01    UI          Mở khu vực  Tài khoản có ít Danh sách   NOT RUN
thông báo   nhất 1 thông    hiển thị
bằng tài    báo             đúng nội
khoản có                    dung và
thông báo                   thời gian;
phân biệt
đã đọc/chưa
đọc         

  NOTI-UI-02    UI          Mở một      ID thông báo    Thông báo   NOT RUN
thông báo   chưa đọc        được đánh
chưa đọc                    dấu đã đọc
nếu thiết
kế quy định
tự động khi
mở          

  NOTI-UI-03    UI          Sử dụng     Thông báo chưa  Trạng thái  NOT RUN
thao tác    đọc             thay đổi
đánh dấu đã                 đúng, số
đọc (nếu                    thông báo
có)                         chưa đọc
cập nhật    

  NOTI-UI-04    UI          Mở thông    Tài khoản không Hiển thị    NOT RUN
báo khi tài có dữ liệu      trạng thái
khoản không                 rỗng phù
có thông                    hợp, không
báo                         lỗi giao
diện        

  NOTI-API-01   API         Lấy danh    Token user A    Chỉ trả     NOT RUN
sách thông                  thông báo
báo với                     thuộc user
token hợp                   A
lệ                                      

  NOTI-API-02   API         Đánh dấu    ID thông báo    API thành   NOT RUN
thông báo   thuộc user A    công; trạng
của chính                   thái đọc
tài khoản                   được lưu
đã đọc                      đúng        

  NOTI-API-03   API         User A thử  ID thông báo    API từ chối NOT RUN
xem/cập     thuộc user B    theo phân
nhật thông                  quyền;
báo của                     không thay
user B                      đổi dữ liệu
user B      
NOTI-API-04   API         Gọi API     Không gửi       API từ chối NOT RUN
thông báo   Authorization   truy cập
khi thiếu                   theo cơ chế
token                       xác thực
5.4. Module quản trị
  ID             Loại        Bước thực hiện Dữ liệu kiểm    Kết quả     Trạng thái
thử             mong đợi    
  ADMIN-UI-01    UI          Đăng nhập      Tài khoản admin Trang quản  NOT RUN
admin và mở    hợp lệ          trị mở
trang quản trị                 đúng; các
khu vực
quản lý
hiển thị
theo quyền  

  ADMIN-UI-02    UI          Mở danh sách   Có dữ liệu mẫu  Danh sách   NOT RUN
dữ liệu quản                   hiển thị
trị (đơn                       đúng, không
hàng/người                     dùng dữ
dùng/tranh                     liệu sai
chấp tùy chức                  tài khoản
năng hiện có)                  hoặc dữ
liệu
hard-code
gây hiểu
nhầm        

  ADMIN-UI-03    UI          Mở chi tiết    ID bản ghi hợp  Thông tin   NOT RUN
một bản ghi    lệ              chi tiết
quản trị                       khớp dữ
liệu
backend     

  ADMIN-UI-04    UI          Thực hiện một  Bản ghi ở trạng Thao tác    NOT RUN
thao tác quản  thái cho phép   được xử lý,
trị hợp lệ     thao tác        có phản hồi
đang được hỗ                   rõ ràng và
trợ                            dữ liệu cập
nhật sau
tải lại     

  ADMIN-UI-05    UI          Đăng nhập bằng Token user      Không truy  NOT RUN
buyer/seller   không phải      cập được
và thử mở      admin           chức năng
trang quản trị                 quản trị;
giao diện
chuyển
hướng hoặc
hiển thị từ
chối truy
cập         

  ADMIN-API-01   API         Gọi endpoint   Token admin hợp API trả dữ  NOT RUN
quản trị bằng  lệ              liệu đúng
token admin                    quyền và
đúng schema 

  ADMIN-API-02   API         Gọi endpoint   Token không có  API từ chối NOT RUN
quản trị bằng  quyền admin     (thường
token                          403); không
buyer/seller                   thực hiện
thao tác    

  ADMIN-API-03   API         Gọi endpoint   Không có        API từ chối NOT RUN
quản trị không Authorization   xác thực
có token                       (thường
401)        
ADMIN-API-04   API         Gửi dữ liệu    ID không tồn    API trả lỗi NOT RUN
quản trị không tại hoặc        phù hợp;
hợp lệ         payload sai     không cập
nhật nhầm
bản ghi
Các endpoint và payload cụ thể phải được đối chiếu với Swagger và
schema hiện tại của dự án. Không dùng tên endpoint giả định làm bằng
chứng kiểm thử.

6. Test log -- ghi kết quả chạy
Điền một dòng cho mỗi lần chạy. Nếu chạy lại sau khi sửa lỗi, tạo dòng
mới và ghi rõ lần chạy.
  Ngày giờ   Test case ID   Môi trường Kết quả    HTTP       PASS/FAIL/BLOCKED   Minh chứng
thực tế    status
(nếu API)                      
  Chưa chạy  SELL-UI-01     Chưa xác   Chưa có    N/A        NOT RUN             Chưa có
nhận       kết quả                                   

  Chưa chạy  SELL-API-01    Chưa xác   Chưa có    N/A        NOT RUN             Chưa có
nhận       kết quả                                   

  Chưa chạy  RATE-UI-02     Chưa xác   Chưa có    N/A        NOT RUN             Chưa có
nhận       kết quả                                   

  Chưa chạy  RATE-API-01    Chưa xác   Chưa có    N/A        NOT RUN             Chưa có
nhận       kết quả                                   

  Chưa chạy  NOTI-UI-01     Chưa xác   Chưa có    N/A        NOT RUN             Chưa có
nhận       kết quả                                   

  Chưa chạy  NOTI-API-01    Chưa xác   Chưa có    N/A        NOT RUN             Chưa có
nhận       kết quả                                   

  Chưa chạy  ADMIN-UI-01    Chưa xác   Chưa có    N/A        NOT RUN             Chưa có
nhận       kết quả                                   
Chưa chạy  ADMIN-API-01   Chưa xác   Chưa có    N/A        NOT RUN             Chưa có
nhận       kết quả
6.1. Mẫu ghi log chi tiết
  Trường                              Nội dung cần ghi
  Test case ID                        Ví dụ SELL-API-03

  Preconditions                       Trạng thái tài khoản, dữ liệu và
quyền trước khi chạy

  Steps                               Các bước đã thực hiện theo đúng thứ
tự

  Test data                           ID, payload đã dùng; che token và
thông tin nhạy cảm

  Expected result                     Kết quả mong đợi trong test case

  Actual result                       Kết quả quan sát được

  Status                              PASS / FAIL / BLOCKED
Evidence                            Ảnh màn hình, response JSON đã che
dữ liệu nhạy cảm, log hoặc video
7. Bug report -- lỗi phát hiện
Hiện chưa có lỗi nào được xác nhận bằng lần chạy thực tế trong tài liệu
này. Khi gặp lỗi, thêm một bản ghi theo mẫu sau.
  Bug ID      Module      Mức độ      Test case   Tiêu đề lỗi Trạng thái
  Chưa ghi    ---         ---         ---         Chưa có lỗi NOT LOGGED
nhận                                            được tái
hiện và xác
nhận        
7.1. Mẫu mô tả lỗi
Bug ID: BUG-XXX
- Module: Seller / Rating / Notification / Admin
- Severity: Critical / High / Medium / Low
- Environment: Frontend, Backend, DB, trình duyệt và phiên bản
- Test case liên quan: ...
- Precondition: ...
- Steps to reproduce:
  1. ...
  2. ...
  3. ...
- Expected result: ...
- Actual result: ...
- Tần suất: Luôn xảy ra / Thỉnh thoảng / Chỉ xảy ra một lần
- Evidence: Ảnh/video, request-response, log
- Nguyên nhân dự kiến: Chỉ ghi khi đã có căn cứ
- Cách sửa: File và phần code đã thay đổi
- Retest: Test case chạy lại sau sửa, kết quả và minh chứng
7.2. Quy tắc ưu tiên lỗi
  Mức độ                              Tiêu chí tham khảo
  Critical                            Lộ dữ liệu, vượt quyền quản trị,
mất dữ liệu nghiêm trọng hoặc hệ
thống không thể sử dụng

  High                                Luồng nghiệp vụ chính không hoạt
động, cập nhật sai đơn/trạng thái
hoặc thao tác quản trị sai

  Medium                              Một chức năng phụ lỗi nhưng có cách
thay thế; dữ liệu hiển thị sai có
phạm vi giới hạn
Low                                 Lỗi giao diện nhỏ, căn lề, nội dung
hoặc thông báo chưa rõ nhưng không
chặn nghiệp vụ
8. Kiểm thử phân quyền và tính toàn vẹn dữ liệu
Đây là nhóm kiểm thử quan trọng, cần thực hiện ít nhất một lần cho mỗi
vai trò.
  ID             Vai trò thực   Hành động      Kết quả mong   Trạng thái
hiện                          đợi            
  AUTH-01        Chưa đăng nhập Truy cập API   Bị từ chối xác NOT RUN
yêu cầu đăng   thực
nhập                          

  AUTH-02        Buyer          Truy cập       Bị từ chối     NOT RUN
trang/API quản quyền
trị                           

  AUTH-03        Seller A       Xem hoặc cập   Không đọc/sửa  NOT RUN
nhật đơn của   được dữ liệu
Seller B       của Seller B   

  AUTH-04        User A         Đọc hoặc cập   Không truy cập NOT RUN
nhật thông báo được dữ liệu
của User B     User B         

  AUTH-05        Buyer          Gửi request    Backend không  NOT RUN
giả mạo trường tin role do
role/admin     client tự gửi;
trong body     quyền được xác
định từ
phiên/token
phía server    
DATA-01        Các vai trò    Tải lại trang  Dữ liệu vẫn    NOT RUN
sau thao tác   nhất quán với
cập nhật       backend, không
chỉ thay đổi
tạm ở giao
diện
9. Tổng hợp kết quả
  Module                          Tổng test case    PASS    FAIL   BLOCKED   NOT RUN
Kênh người bán                               9       0       0         0         9
Đánh giá                                     9       0       0         0         9
Thông báo                                    8       0       0         0         8
Quản trị                                     9       0       0         0         9
Phân quyền/toàn vẹn dữ liệu                  6       0       0         0         6
Tổng                                41   0   0     0    41
Số lượng ở bảng tổng hợp là số ca kiểm thử được lập kế hoạch trong tài
liệu. Cập nhật các cột PASS/FAIL/BLOCKED/NOT RUN sau khi chạy. Không
giữ số liệu mặc định nếu đã thay đổi hoặc bổ sung test case.

10. Checklist minh chứng nghiệm thu
- [ ] Ảnh giao diện kênh người bán: danh sách và chi tiết đơn.
- [ ] Ảnh thao tác cập nhật trạng thái đơn.
- [ ] Ảnh danh sách đánh giá và kết quả gửi đánh giá.
- [ ] Ảnh danh sách thông báo và trạng thái đã đọc/chưa đọc.
- [ ] Ảnh trang quản trị và một thao tác quản trị hợp lệ.
- [ ] Swagger: request/response thành công cho từng module.
- [ ] Swagger: request bị từ chối khi thiếu token hoặc sai quyền.
- [ ] Test log có ngày giờ, kết quả thực tế và test case ID.
- [ ] Bug report có bước tái hiện và minh chứng cho từng lỗi FAIL.
- [ ] Kết quả retest sau khi sửa lỗi thuộc phạm vi phụ trách.
- [ ] Link/file minh chứng đã được đính kèm vào task.
Lưu ý bảo mật: Không chụp hoặc công khai mật khẩu, access token,
refresh token, cookie, email/điện thoại thật hay dữ liệu cá nhân. Cần
che các thông tin này trước khi nộp ảnh/log.
11. Điều kiện đề xuất gửi nghiệm thu
Chỉ gửi nghiệm thu khi:
1. Môi trường kiểm thử được xác nhận và chạy ổn định.
2. Các test case trọng yếu của cả bốn module đã được chạy.
3. Các lỗi Critical/High (nếu có) đã được xử lý hoặc có xác nhận hướng
   xử lý.
4. Lỗi đã sửa được retest và có log.
5. Có minh chứng UI và API tương ứng.
6. Test log phản ánh đúng kết quả thực tế, không để trạng thái NOT RUN
   nhưng kết luận đã hoàn thành.
12. Kết luận hiện tại
- Đã xây dựng bộ test case ban đầu cho bốn module và nhóm phân quyền.
- Đã chuẩn bị biểu mẫu test log, bug report và checklist minh chứng.
- Chưa chạy kiểm thử thực tế: chưa có kết quả PASS/FAIL được xác
  nhận.
- Chưa xác nhận lỗi thực tế: cần ghi lỗi sau khi tái hiện trên môi
  trường chạy.
- Trạng thái nghiệm thu hiện tại: CHƯA ĐỦ MINH CHỨNG -- CẦN CHẠY
  TEST.
Bước tiếp theo là xác nhận frontend/backend/Swagger và tài khoản kiểm
thử, sau đó chạy từng test case, cập nhật test log, sửa lỗi thuộc phạm
vi phụ trách và retest.