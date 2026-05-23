let allReviews = [];
let reviewSet = new Set(); // chống trùng

// Fix lỗi encoding (phòng hờ)
function fixEncoding(str) {
    try {
        return decodeURIComponent(escape(str));
    } catch {
        return str;
    }
}

// Escape CSV (tránh lỗi dấu phẩy, xuống dòng)
function escapeCSV(text) {
    if (!text) return '""';
    return `"${text.replace(/"/g, '""')}"`;
}

async function scrapePages(pages = 70) {

    for (let i = 0; i < pages; i++) {

        console.log("Đang lấy trang", i + 1);

        // Scroll để load dữ liệu
        window.scrollTo(0, document.body.scrollHeight);
        await new Promise(r => setTimeout(r, 5000));

        let reviewBlocks = document.querySelectorAll('.A7MThp');

        reviewBlocks.forEach(block => {

            let stars = block.querySelectorAll('.BnXxkm svg').length;

            let fullText = block.innerText;
            let lines = fullText.split("\n");

            let date = lines.find(l => l.match(/\d{4}-\d{2}-\d{2}/)) || "";
            let phanLoai = lines.find(l => l.includes("Phân loại hàng")) || "";
            let muiHuong = lines.find(l => l.includes("Hương thơm")) || "";

            let reviewCleaned = lines
                .filter(l => 
                    !l.includes("Phân loại hàng") &&
                    !l.includes("Hương thơm") &&
                    !l.match(/\d{4}-\d{2}-\d{2}/) &&
                    l.trim().length > 5
                )
                .join(" ")
                .replace(/\n/g, " ")
                .trim();

            // ===== CHỐNG TRÙNG =====
            let uniqueKey = stars + "|" + date + "|" + reviewCleaned;

            if (reviewSet.has(uniqueKey)) {
                console.log("Bỏ qua review trùng...");
                return;
            }

            reviewSet.add(uniqueKey);

            allReviews.push({
                Rating: stars,
                Date: date,
                Phan_loai_hang: fixEncoding(phanLoai),
                Mui_huong: fixEncoding(muiHuong),
                Review_cleaned: fixEncoding(reviewCleaned)
            });

        });

        // Nút next
        let nextBtn = document.querySelector('button.shopee-icon-button--right');

        if (!nextBtn || nextBtn.disabled) {
            console.log("Đã đến trang cuối");
            break;
        }

        nextBtn.click();
        await new Promise(r => setTimeout(r, 5000));
    }

    console.log("Hoàn thành!");
    console.log("Tổng review:", allReviews.length);

    // ===== EXPORT CSV =====
    let csv = "Rating,Date,Phan_loai_hang,Mui_huong,Review_cleaned\n";

    allReviews.forEach(item => {
        csv += `${item.Rating},${escapeCSV(item.Date)},${escapeCSV(item.Phan_loai_hang)},${escapeCSV(item.Mui_huong)},${escapeCSV(item.Review_cleaned)}\n`;
    });

    // ✅ THÊM BOM để fix tiếng Việt trong Excel
    const blob = new Blob(["\uFEFF" + csv], { type: "text/csv;charset=utf-8;" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = "reviews_shopee.csv";
    link.click();

    console.log("Đã export file CSV!");
}

// 👉 Chạy
scrapePages(70);
