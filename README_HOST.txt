FREE FIRE - HOST MOD ASSET QUA GITHUB ACTIONS + GITHUB PAGES
===========================================================

Trong repo da co san:
  android/1.132.11/fileinfo                                     (da patch hash)
  android/1.132.11/gameassetbundles/avatar/assetindexer....     (bundle mod)
  .github/workflows/pages.yml                                   (deploy Pages + ghi url.txt)
  tools/write_url.py                                            (tao url.txt sau khi deploy)
  tools/build_abhot_url.py                                      (tao lai fileinfo khi doi bundle)
  tools/check_host.py                                           (kiem tra hash file host)

CAC BUOC (lam tren github.com, ~2 phut)
---------------------------------------
1. Tao repo moi, PUBLIC (Pages free chi chay voi repo public),
   vd ten: ff-abhot-host

2. Upload toan bo noi dung trong zip nay vao thu muc goc cua repo,
   nhanh main. Keo-tha file/zip giai nen vao trang repo la duoc.
   Luu y: thu muc .github phai nam o goc repo (khong duoc bo vao thu muc con).

3. Vao Settings -> Pages -> Build and deployment -> Source: chon "GitHub Actions".
   (Khong can chon branch, khong can Jekyll.)

4. Vao tab Actions, doi workflow "Deploy Pages + write url.txt" chay xong (xanh).

5. Xong workflow se TU TAO file url.txt o thu muc goc repo, noi dung 1 dong:
     https://<username>.github.io/<ten-repo>/
   (workflow tu commit file nay lai vao main — khong can lam gi them)

   Lay url bang 2 cach:
   - Mo file url.txt trong repo, copy dong dau tien
   - Hoac mo: https://<username>.github.io/<ten-repo>/url.txt
     (nếu muốn máy khác tự đọc)

   Kiem tra nhanh:
     https://<username>.github.io/<ten-repo>/android/1.132.11/fileinfo
   mo ra phai thay noi dung fileinfo (chu co dau phay), khong phai 404.

   Neu dat ten repo la <username>.github.io thi url.txt se la:
     https://<username>.github.io/

6. Dat vao LocalConfig:
     ABHotUpdaeCDNAddr = "https://<username>.github.io/<ten-repo>/"
   (co dau / o cuoi — url.txt da co san dau / nay)

   Game se goi:
     {base}android/1.132.11/fileinfo
     {base}android/1.132.11/gameassetbundles/avatar/assetindexer.<hash>

7. Vao game xem avatar. Neu khong doi, xoa cache game (khong xoa cache_res
   neu ban chi host 1 file avatar) roi thu lai.

CAU HINH WORKFLOW (ban can biet)
--------------------------------
- Quyen ghi repo: workflow dung GITHUB_TOKEN co san, khong can tao PAT.
  (permissions: contents: write, pages: write, id-token: write)
- Khong lap vo han: push nao chi doi url.txt thi bi bo qua
  (paths-ignore url.txt), va commit tu dong co [skip ci].
- Doi ten nhanh main -> master: sua 2 cho trong pages.yml
  (branches: [main] va ref mac dinh) hoac doi ten nhanh.
- url.txt duoc tao boi tools/write_url.py tu page_url that cua
  actions/deploy-pages, nen luon dung ke ca khi repo la <user>.github.io.

LUU Y
-----
- Pages cache ~10 phut. Vua upload xong ma 404/khong doi thi doi 5-10 phut.
- Repo PUBLIC thi ai cung xem duoc file, nhung day chi la bundle mod.
- Moi lan sua file: push len main -> workflow tu deploy lai + cap nhat url.txt.
- Doi bundle khac: chay
    python3 tools/build_abhot_url.py <file_mod> avatar/assetindexer \
        --platform android --version 1.132.11 --base https://<host>/ \
        --gz-out ./android --patch-fileinfo ./android/1.132.11/fileinfo
  Kiem tra: python3 tools/check_host.py android/1.132.11
  roi push lai.
- Gioi han GitHub Pages free: site <= 1GB, ~100GB bang thong / thang.
