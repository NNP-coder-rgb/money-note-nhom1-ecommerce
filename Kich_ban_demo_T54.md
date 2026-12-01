BÁO CÁO CHUẨN BỊ VÀ KỊCH BẢN TẬP DƯỢT DEMO HYBRID.STORE
\(Demo\) T54 -- Tập dượt demo
Mã task: TF224FF
Người thực hiện: Nguyễn Khả Minh Đức (B25DTCN087)
Hạn hoàn thành: 27/11/2026
Trạng thái task: Đang làm -- cần hoàn thiện minh chứng
Ngày lập tài liệu: 27/11/2026

Tiêu chí chấp nhận (Acceptance Criteria): Kịch bản chạy trơn, không
phải sửa dữ liệu bằng tay.
Lưu ý về tính trung thực của minh chứng: Tài liệu này được xây
dựng từ báo cáo phân tích source code của Antigravity và thông tin
task. Tại thời điểm lập tài liệu, môi trường chạy thử chưa được thiết
lập và cả hai lần chạy demo chưa được thực hiện. Vì vậy, không ghi
nhận kết quả PASS hoặc thời lượng chạy giả định. Các mục kiểm thử sẽ
được cập nhật sau khi chạy thực tế.

1. Mục tiêu và phạm vi demo
User Story: Là nhóm dự án, tôi muốn tập dượt demo trọn kịch bản, để
buổi trình diễn thật chạy trơn.

Kịch bản nghiệp vụ cần kiểm tra:
1. Khách truy cập xem sản phẩm.
2. Người mua đặt hàng có sử dụng cơ chế ký quỹ Escrow.
3. Người bán xác nhận và bàn giao hàng cho đơn vị vận chuyển.
4. Người mua xác nhận đã nhận hàng; tiền ký quỹ được mở khóa và giải
   ngân cho người bán.
5. Người mua mở một tranh chấp.
6. Admin tiếp nhận và xử lý tranh chấp.
Phạm vi tập dượt: Demo giao diện (UI) kết hợp kiểm tra API bằng
Swagger (/docs). Hai phần được đánh giá riêng: thao tác trên UI không
mặc nhiên chứng minh API hoặc database đã được cập nhật.
Lưu ý về luồng nghiệp vụ
Bước xác nhận nhận hàng và giải ngân thường kết thúc luồng đơn hàng;
trong khi mở tranh chấp cần một đơn hàng còn đủ điều kiện khiếu nại và
tiền ký quỹ chưa được giải ngân. Để trình diễn được cả hai nhánh mà
không sửa dữ liệu bằng tay, nên chuẩn bị hai đơn hàng thử nghiệm độc
lập:
- Đơn A -- giao dịch thành công: đặt hàng → seller giao hàng →
  buyer xác nhận nhận hàng → kiểm tra giải ngân.
- Đơn B -- giao dịch có tranh chấp: đặt hàng → seller giao hàng
  (nếu quy trình yêu cầu) → buyer mở tranh chấp → admin xử lý → kiểm
  tra hoàn tiền/giải ngân theo phán quyết.
Không dùng một đơn đã hoàn tất và giải ngân để tiếp tục giả định rằng
khoản tiền vẫn đang bị giữ trong Escrow.
2. Phân vai và dữ liệu kiểm thử
Báo cáo phân tích source code trước đó ghi nhận một số tài khoản được
khai báo trong backend/seed_data.py. Đây là thông tin đọc từ source,
chưa xác nhận đăng nhập thành công trên môi trường chạy thực tế.
  Vai trò                 Tài khoản được ghi nhận  Mục đích
trong source             
  Buyer                   tuananh@gmail.com      Xem đơn hàng, đặt hàng
và thao tác nhận
hàng/khiếu nại

  Seller                  minhhoang@gmail.com    Kiểm tra đơn hàng, thao
tác giao hàng và ví
Admin                   admin@hybridstore.vn   Kiểm tra danh sách
hoặc username admin    tranh chấp và xử lý
case
Lưu ý: Mật khẩu và thông tin đăng nhập phải được đối chiếu trực tiếp
với seed hiện tại trước khi sử dụng. Không đưa mật khẩu thật hoặc token
đăng nhập vào ảnh minh chứng công khai.
Dữ liệu mẫu được báo cáo ghi nhận
  Nguồn                               Dữ liệu
  Backend seed                        4 sản phẩm, 1 đơn hàng mẫu
ORD-928374, 1 tranh chấp mẫu
DSP-20261118-9941

  Frontend mock                       Có dữ liệu sản phẩm và một số đơn
hàng mẫu hardcode
Khác biệt dữ liệu                   ID sản phẩm trong mock frontend có
thể là chuỗi, trong khi
API/database sử dụng ID số
Các dữ liệu trên cần được kiểm tra lại khi khởi chạy môi trường riêng.
Không coi dữ liệu mock frontend là bản ghi đã tồn tại trong database.
3. Kịch bản demo chi tiết
Bước 1: Khách truy cập xem hàng
Vai trò: Guest
Khu vực giao diện: Trang chủ, danh mục, chi tiết sản phẩm, giỏ hàng.

Thao tác: 1. Mở trang chủ khi chưa đăng nhập. 2. Truy cập danh mục
sản phẩm. 3. Tìm kiếm/lọc sản phẩm. 4. Mở trang chi tiết sản phẩm. 5.
Thử thêm sản phẩm vào giỏ hàng.

Kết quả mong đợi: - Trang sản phẩm hiển thị thông tin cơ bản. - Có
thể xem sản phẩm khi chưa đăng nhập. - Thao tác thêm giỏ hàng cập nhật
giao diện giỏ hàng.

Kiểm tra bổ sung bằng Swagger: - Gọi API danh sách sản phẩm
GET /api/v1/products nếu endpoint có trong cấu hình hiện tại. - Đối
chiếu dữ liệu API với sản phẩm hiển thị trên UI.

Evidence cần lưu: - Trang chủ. - Danh mục/kết quả tìm kiếm. - Trang
chi tiết sản phẩm. - Giỏ hàng sau khi thêm sản phẩm.

Trạng thái: Chưa chạy thực tế.
Bước 2: Buyer đặt hàng có ký quỹ Escrow
Vai trò: Buyer
Khu vực giao diện: Đăng nhập, giỏ hàng, checkout, danh sách đơn
hàng.

Thao tác: 1. Đăng nhập bằng tài khoản Buyer đã xác minh. 2. Mở giỏ
hàng và chuyển đến checkout. 3. Chọn phương thức thanh toán phù hợp với
chức năng thực tế của hệ thống. 4. Xác nhận đặt hàng. 5. Ghi lại mã đơn
hàng trả về.

Kết quả mong đợi: - Đơn hàng được tạo thành công. - Dữ liệu đơn hàng
được lưu ở backend. - Nếu nghiệp vụ sử dụng Escrow, số tiền phải được
ghi nhận là tiền đang tạm giữ. - Có giao dịch tương ứng trong lịch sử
Escrow.

Kiểm tra bằng Swagger: - POST /api/v1/orders/ -
GET /api/v1/escrow/wallet - GET /api/v1/escrow/transactions

Chỉ gọi các endpoint với request schema và tham số thực tế được Swagger
hiển thị. Không tự đoán payload.

Điểm cần chú ý từ phân tích source: Báo cáo trước ghi nhận checkout
có khả năng gửi payload không khớp OrderCreate, dẫn đến API lỗi và
fallback sang localStorage. Báo cáo cũng ghi nhận OrderService chưa tích
hợp thao tác giữ tiền Escrow. Cần kiểm chứng bằng response thực tế.

Evidence cần lưu: - Màn hình checkout. - Thông báo kết quả đặt
hàng. - Mã đơn hàng. - Response API tạo đơn. - Response ví và lịch sử
giao dịch Escrow trước/sau khi đặt đơn.

Trạng thái: Chưa chạy thực tế.
Bước 3: Seller xác nhận và giao hàng
Vai trò: Seller
Khu vực giao diện: Seller dashboard/quản lý đơn hàng.

Thao tác: 1. Đăng nhập bằng tài khoản Seller đã xác minh. 2. Mở danh
sách đơn hàng. 3. Tìm đơn hàng vừa được tạo ở Bước 2. 4. Thử thao tác
xác nhận/bàn giao vận chuyển nếu UI hỗ trợ. 5. Ghi lại trạng thái mới
của đơn hàng.

Kết quả mong đợi: - Seller nhìn thấy đúng đơn hàng vừa được Buyer
đặt. - Trạng thái đơn hàng thay đổi theo quy trình. - Thay đổi được lưu
ở backend và có thể truy vấn lại.

Kiểm tra bằng Swagger: - Kiểm tra endpoint danh sách đơn hàng. -
Kiểm tra endpoint cập nhật trạng thái, dự kiến
PUT /api/v1/orders/{order_id}/status nếu đúng với Swagger hiện tại. -
Đọc lại đơn hàng để xác nhận trạng thái.

Điểm cần chú ý từ phân tích source: Báo cáo trước ghi nhận Seller
dashboard có dữ liệu đơn hàng hardcode và thao tác giao hàng có thể chỉ
thay đổi trạng thái trong JavaScript, không cập nhật backend.

Evidence cần lưu: - Danh sách đơn hàng trên Seller UI. - Màn hình
trước/sau thao tác giao hàng. - Response API cập nhật trạng thái. - Kết
quả đọc lại đơn hàng.

Trạng thái: Chưa chạy thực tế.
Bước 4: Buyer xác nhận nhận hàng và kiểm tra giải ngân
Vai trò: Buyer và Seller
Khu vực giao diện: Buyer orders/order detail và Seller wallet.

Thao tác: 1. Đăng nhập Buyer. 2. Mở đơn A đang ở trạng thái phù hợp
để xác nhận nhận hàng. 3. Thực hiện thao tác xác nhận đã nhận hàng. 4.
Đăng nhập Seller ở phiên trình duyệt riêng. 5. Kiểm tra số dư ví và lịch
sử giao dịch.

Kết quả mong đợi: - Đơn A chuyển sang trạng thái hoàn tất. - Khoản
tiền đang bị giữ được chuyển sang số dư khả dụng của Seller theo đúng
nghiệp vụ. - Sổ giao dịch ghi nhận giải ngân. - Không cần sửa trực tiếp
database để tạo ra kết quả.

Kiểm tra bằng Swagger: - Endpoint cập nhật trạng thái đơn hàng. -
GET /api/v1/escrow/wallet - GET /api/v1/escrow/transactions

Điểm cần chú ý từ phân tích source: Báo cáo trước ghi nhận thao tác
Buyer xác nhận nhận hàng có thể chỉ cập nhật localStorage; OrderService
chưa gọi thao tác release payout của EscrowService.

Evidence cần lưu: - Đơn A trước và sau xác nhận nhận hàng. -
Response API cập nhật trạng thái. - Ví Seller trước và sau giải ngân. -
Giao dịch release payout.

Trạng thái: Chưa chạy thực tế.
Bước 5: Buyer mở tranh chấp trên đơn B
Vai trò: Buyer
Khu vực giao diện: Buyer orders và trang dispute.

Thao tác: 1. Dùng đơn B riêng biệt, chưa hoàn tất giải ngân. 2. Đăng
nhập Buyer. 3. Mở chức năng khiếu nại/tranh chấp. 4. Nhập lý do và mô tả
theo form thực tế. 5. Gửi yêu cầu và ghi lại mã tranh chấp nếu được tạo.

Kết quả mong đợi: - Tranh chấp được tạo và lưu ở backend. - Tranh
chấp liên kết đúng với đơn B và Buyer. - Trạng thái đơn hàng/tranh chấp
được cập nhật theo nghiệp vụ. - Khoản tiền Escrow liên quan không bị
giải ngân trong thời gian tranh chấp, nếu quy tắc nghiệp vụ quy định như
vậy.

Kiểm tra bằng Swagger: - POST /api/v1/disputes/ -
GET /api/v1/disputes/ - Endpoint xem chi tiết tranh chấp nếu có.

Điểm cần chú ý từ phân tích source: Báo cáo trước ghi nhận trang
dispute có thể chưa có form tạo tranh chấp mới và một số lời gọi API
chat có thể sai tham số.

Evidence cần lưu: - Form khiếu nại. - Thông báo tạo tranh chấp. - Mã
tranh chấp. - Response API và trạng thái đơn B. - Ví Escrow liên quan
trước/sau khi mở tranh chấp.

Trạng thái: Chưa chạy thực tế.
Bước 6: Admin tiếp nhận và xử lý tranh chấp
Vai trò: Admin
Khu vực giao diện: Admin dispute management và trang chi tiết tranh
chấp.

Thao tác: 1. Đăng nhập Admin bằng tài khoản đã xác minh. 2. Mở danh
sách tranh chấp. 3. Chọn đúng tranh chấp vừa tạo ở Bước 5. 4. Kiểm tra
thông tin đơn hàng và nội dung khiếu nại. 5. Chọn phương án xử lý có sẵn
trong hệ thống. 6. Xác nhận xử lý. 7. Kiểm tra trạng thái tranh chấp,
đơn hàng và ví liên quan.

Kết quả mong đợi: - Chỉ Admin có quyền xử lý tranh chấp. - Tranh
chấp chuyển sang trạng thái kết thúc phù hợp. - Đơn hàng và ví Escrow
được cập nhật nhất quán theo phán quyết. - Có giao dịch tài chính tương
ứng trong sổ giao dịch. - Không cần sửa dữ liệu bằng tay.

Kiểm tra bằng Swagger: - GET /api/v1/disputes/ -
POST /api/v1/disputes/{id}/resolve - Đọc lại dispute, order, wallet và
escrow transactions.

Điểm cần chú ý từ phân tích source: Báo cáo trước ghi nhận thao tác
resolve có thể chưa cập nhật ví Escrow; UI Admin có nút mock và có nguy
cơ dùng dispute ID hardcode. Cần kiểm tra quyền và ID thực tế trước khi
kết luận.

Evidence cần lưu: - Danh sách tranh chấp trong Admin. - Chi tiết
tranh chấp được chọn. - Response API xử lý. - Trạng thái dispute/order
sau xử lý. - Ví Buyer/Seller và giao dịch Escrow sau phán quyết.

Trạng thái: Chưa chạy thực tế.
4. Kế hoạch chạy thử hai lần
4.1. Lần chạy thử 1 -- Kiểm tra hiện trạng
Mục tiêu: Chạy từng bước trên source hiện tại, ghi nhận chính xác
chức năng nào hoạt động, lỗi nào xuất hiện và bước nào bị chặn.
            STT Nội dung kiểm Kết quả mong đợi       Kết quả thực  Trạng thái
                tra                                  tế            

              1 Guest xem và  UI hiển thị và thao    Chưa chạy     NOT TESTED
                tìm sản phẩm  tác được                             

              2 Buyer tạo đơn Đơn được lưu backend,  Chưa chạy     NOT TESTED
                có Escrow     tiền được giữ                        

              3 Seller nhận   Seller thấy đúng đơn,  Chưa chạy     NOT TESTED
                và giao đơn   trạng thái cập nhật                  

              4 Buyer xác     Đơn hoàn tất, tiền     Chưa chạy     NOT TESTED
                nhận nhận     được giải ngân                       
                hàng                                               

              5 Buyer mở      Dispute được tạo và    Chưa chạy     NOT TESTED
                tranh chấp    tiền được bảo toàn                   
                đơn B                                              

              6 Admin xử lý   Dispute/order/wallet   Chưa chạy     NOT TESTED
                tranh chấp    đồng bộ                              

Nhật ký lỗi lần 1:

  Mã lỗi    Mô tả                        Bước phát hiện   Bằng chứng   Mức độ   Trạng thái
  Chưa có   Chưa chạy kiểm thử thực tế   ---              ---          ---      Chưa xác định
4.2. Lần chạy thử 2 -- Kiểm tra lại
Điều kiện bắt đầu: Chỉ thực hiện sau khi đã hoàn thành lần 1, thống
nhất cách xử lý lỗi với nhóm và có môi trường dữ liệu thử nghiệm riêng.
Không tự sửa code nhóm.
            STT Nội dung kiểm Kết quả mong  Kết quả thực  Trạng thái
                tra           đợi           tế            

              1 Khởi tạo lại  Dữ liệu sẵn   Chưa chạy     NOT TESTED
                dữ liệu thử   sàng, không                 
                nghiệm độc    sửa tay                     
                lập                                       

              2 Guest xem và  UI hoạt động  Chưa chạy     NOT TESTED
                tìm sản phẩm  ổn định                     

              3 Buyer tạo đơn Đơn và tiền   Chưa chạy     NOT TESTED
                có Escrow     ký quỹ được                 
                              ghi nhận đúng               

              4 Seller nhận   Trạng thái    Chưa chạy     NOT TESTED
                và giao đơn   đồng bộ                     
                              backend                     

              5 Buyer xác     Giải ngân     Chưa chạy     NOT TESTED
                nhận nhận     đúng một lần                
                hàng                                      

              6 Buyer mở      Dispute được  Chưa chạy     NOT TESTED
                tranh chấp    tạo, tiền                   
                đơn B         không bị giải               
                              ngân sai                    

              7 Admin xử lý   Phán quyết và Chưa chạy     NOT TESTED
                tranh chấp    số dư đồng bộ               

Nhật ký lỗi lần 2:

  Mã lỗi    Mô tả                      Bước phát hiện   Bằng chứng   Mức độ   Trạng thái
  Chưa có   Chưa chạy kiểm thử lần 2   ---              ---          ---      Chưa xác định

Không được ghi "đã chạy hai lần", "không có lỗi" hoặc "PASS" trước khi
có nhật ký và evidence thực tế của cả hai lần.
5. Các vấn đề cần đối chiếu từ phân tích source code
Các mục dưới đây là phát hiện qua đọc code trong báo cáo
Antigravity, chưa phải lỗi đã được tái hiện bằng runtime test.
  Mã                Vấn đề được báo   Mức độ đề xuất    Ảnh hưởng tới
cáo                                 demo
  ERR-01            OrderService chưa Critical          Bước 2 và 4
tích hợp giữ tiền
và giải ngân
Escrow                              

  ERR-02            DisputeService    Critical          Bước 6
chưa cập nhật ví
Escrow khi xử lý
tranh chấp                          

  ERR-03            Payload checkout  Critical          Bước 2
có thể không khớp
schema
OrderCreate                         

  ERR-04            Buyer/Seller có   Critical          Bước 3 và 4
thể đang dùng
localStorage hoặc
dữ liệu hardcode
thay vì cùng
nguồn backend                       

  ERR-05            UI tạo tranh      High              Bước 5 và 6
chấp/chat/Admin
có phần chưa kết
nối hoặc truyền
tham số chưa đúng                   

  ERR-06            Một số endpoint   High              Bước 3, 5 và 6
cập nhật/phân xử
có thể thiếu kiểm
tra phân quyền                      

  ERR-07            Có lời gọi        Medium            Bước 2 và 4
getUserWallet
trong khi API
helper được báo
cáo chỉ có
getWallet;
Quick-Fill có thể
không khớp seed                     
ERR-08            Một số thuộc tính Medium            Không thuộc luồng
KYC trong admin                     chính, nhưng ảnh
service có thể                      hưởng chức năng
không khớp model                    Admin
Nguyên tắc xử lý: Chuyển các lỗi cần sửa cho đúng thành viên phụ
trách. Người thực hiện task T54 chỉ ghi nhận, tái hiện, chụp minh chứng
và review; không tự ý sửa file của thành viên khác.
6. Chuẩn bị môi trường kiểm thử an toàn
Theo báo cáo phân tích, máy đã có Python 3.12.10 và Node.js v24.13.1;
tuy nhiên backend chưa có virtual environment, chưa cài dependencies và
chưa có SQLite database. Cấu hình mặc định có khả năng sử dụng MySQL.

Các nguyên tắc an toàn:
1. Không chạy seed_data.py hoặc create_tables.py trước khi đọc và
   xác nhận chính xác cấu hình database.
2. Không kết nối MySQL dùng chung của nhóm.
3. Chỉ sử dụng database SQLite riêng dành cho demo sau khi xác minh
   cách ứng dụng đọc biến môi trường.
4. Không tạo hoặc sửa .env chung của dự án nếu chưa được nhóm cho
   phép.
5. Kiểm tra .gitignore để chắc chắn database thử nghiệm, virtual
   environment và file chứa secrets không bị đưa vào commit.
6. Không push, reset, pull hoặc đổi branch trong quá trình chuẩn bị nếu
   chưa có yêu cầu.
Trạng thái môi trường: Chưa xác minh xong cấu hình database và chưa
khởi chạy backend. Chưa được phép kết luận môi trường demo đã an toàn.
7. Danh sách evidence cần nộp
                STT Evidence         Nội dung cần chứng Trạng thái
                                     minh               

                  1 UI -- Guest      Xem danh mục, chi  Chưa có
                                     tiết sản phẩm, giỏ 
                                     hàng               

                  2 UI -- Buyer      Checkout và kết    Chưa có
                                     quả tạo đơn        

                  3 API -- Order     Request/response   Chưa có
                                     tạo đơn và đọc lại 
                                     đơn                

                  4 API -- Escrow    Wallet và          Chưa có
                                     transaction        
                                     trước/sau giữ tiền 

                  5 UI/API -- Seller Seller thấy đơn và Chưa có
                                     cập nhật trạng     
                                     thái               

                  6 UI/API -- Buyer  Đơn hoàn tất và    Chưa có
                    nhận hàng        giao dịch giải     
                                     ngân               

                  7 UI/API --        Tạo tranh chấp và  Chưa có
                    Dispute          trạng thái đơn     
                                     liên quan          

                  8 UI/API -- Admin  Xử lý tranh chấp   Chưa có
                                     và kết quả tài     
                                     chính              

                  9 Nhật ký chạy thử Checklist có kết   Chưa có
                    lần 1            quả thực tế và ảnh 
                                     minh chứng         

                 10 Nhật ký chạy thử Checklist chạy lại Chưa có
                    lần 2            độc lập và ảnh     
                                     minh chứng         

Khi chụp Swagger, cần che token, cookie, mật khẩu, thông tin cá nhân và
dữ liệu nhạy cảm. Giữ lại status code, endpoint, request đã loại bỏ
secrets và response cần chứng minh.
8. Review theo Acceptance Criteria
Acceptance Criteria: "Kịch bản chạy trơn, không phải sửa dữ liệu
bằng tay."
  Tiêu chí                Cách đánh giá           Kết quả hiện tại
  Hoàn thành luồng Guest  Chạy UI và đối chiếu    NOT TESTED
→ Buyer → Seller        API/database            

  Tạo đơn và giữ tiền     Kiểm tra order, wallet, NOT TESTED
Escrow                  transaction             

  Xác nhận nhận hàng và   Kiểm tra trạng thái đơn NOT TESTED
giải ngân               và sổ giao dịch         

  Tạo và xử lý tranh chấp Kiểm tra dispute, order NOT TESTED
và wallet               

  Không sửa dữ liệu bằng  Theo dõi toàn bộ quá    NOT TESTED
tay                     trình chạy thử          
Chạy lại được lần thứ   Thực hiện lại trên dữ   NOT TESTED
hai                     liệu thử nghiệm độc lập
Kết luận Acceptance Criteria hiện tại
BLOCKED -- Chưa đủ điều kiện kết luận đạt.

Lý do: - Chưa khởi chạy môi trường backend. - Chưa xác minh database thử
nghiệm độc lập. - Chưa thực hiện hai lần chạy demo. - Báo cáo phân tích
source đã nêu các điểm chưa đồng bộ giữa checkout, Order, Escrow,
Seller, Dispute và Admin.

Không ghi PASS cho đến khi có đủ bằng chứng chạy thực tế.
9. Kế hoạch hành động tiếp theo
1. Hoàn tất kiểm tra cấu hình database và xác nhận môi trường SQLite
   độc lập.
2. Khởi chạy backend và xác nhận health check/Swagger hoạt động.
3. Kiểm tra UI từng trang, ghi nhận phần nào hoạt động và phần nào chỉ
   là mock.
4. Kiểm tra API từng nhóm chức năng trên Swagger; không gửi request làm
   thay đổi dữ liệu nếu chưa xác định rõ tác động.
5. Thực hiện lần chạy thử thứ nhất và lập nhật ký lỗi.
6. Gửi lỗi cho thành viên phụ trách để thống nhất phương án xử lý.
7. Khi nhóm xác nhận môi trường/code đã sẵn sàng, thực hiện lần chạy
   thử thứ hai.
8. Hoàn thiện evidence và đánh giá Acceptance Criteria trước khi gửi
   nghiệm thu.
10. Kết luận
Tại thời điểm lập tài liệu, task T54 đã có kịch bản demo, danh sách điểm
cần kiểm tra, checklist hai lần chạy và kế hoạch evidence.

Tuy nhiên, chưa có bằng chứng xác nhận hệ thống đã chạy thành công
toàn bộ kịch bản. Các lỗi được liệt kê hiện là kết quả phân tích
source code, cần được kiểm chứng qua UI và Swagger.

Trạng thái đề xuất: Đang chuẩn bị kiểm thử -- BLOCKED chờ xác minh
môi trường và thực hiện dry-run.

Người thực hiện: Nguyễn Khả Minh Đức (B25DTCN087)