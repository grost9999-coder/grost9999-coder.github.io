# 瀚本數位
公開網站使用 GitHub Pages 的 main 根目錄。Python 3.12 只需要標準函式庫。
1. 編輯 products.json，slug 為永久網址。status 使用已上架、開發中、試用版、內部使用、原型或品牌介紹。只有已上架的項目可填台灣 App Store 連結。第一筆為攤商記帳王。版本及價格在 build.py 的 stall 分支更新。
2. guides.json 的每筆資料依序為網址短名、標題、摘要及各段標題與本文。僅使用可信文字內容。
3. 執行 python build.py，再用 python check.py 驗證。使用 python -m http.server 8000 預覽。提交產生的 HTML 和 sitemap.xml。移除項目時同步刪除舊目錄。不要刪除首頁 Search Console 驗證碼。
4. /stats/ 只顯示本機紀錄。要彙整同意分享者的流量，在 stats.js 第一個常數 measurementId 填入公開 G- 評估 ID。不要放入任何私鑰。使用者在頁尾「流量與隱私」同意後才會載入 Google Analytics。請在 GA4 資料串流停用自動加強型評估，避免重複計數。事件 page_view、calculator_use、product_click、app_store_click 帶 entry_source，並未追蹤實際下載、營收或訂閱。可用 ?utm_source=line 測試。請以 App Store Connect 的下載與訂閱報表核對。
