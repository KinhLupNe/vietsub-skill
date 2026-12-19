// MẪU credit Việt hóa CHUẨN của Kính Lúp (Unity UGUI, BepInEx) — dùng ẢNH BANNER credit_kinhlup.png (cùng thư mục mẫu này).
// Cách dùng:
//   1. Chép credit_kinhlup.png vào dự án (vd credit/credit_kinhlup.png); bộ đóng gói copy vào <game>/BepInEx/VietHoa/credit/.
//   2. Chép đoạn dưới vào plugin; đặt ThuMuc = <game>/BepInEx/VietHoa, L = logger.
//   3. Gọi CreditMau.VeCredit(<Transform nhóm nút menu tiêu đề>) mỗi khung hình / mỗi lần vào màn tiêu đề
//      (lần đầu tạo, lần sau chỉ ẩn/hiện theo menu: không hiện lúc cảnh tiêu đề đang chạy logo).
//   4. Chỉnh vị trí (anchoredPosition) vào góc trống, không đè nút/logo/số phiên bản; CREDIT_RONG = độ rộng hiển thị.
// Hiệu ứng: trỏ chuột → viền sáng + banner nhích to + icon nhân vật nảy to, lắc nhẹ; nhấn → mở Facebook.
// CREDIT_ICON = ô icon nhân vật trong ảnh 1080×320 (px, gốc dưới trái) — đổi ảnh thì đo lại.
// Đã dùng thật: Unity 2022.3 Mono, 2026-12 (Mansha300 3). Cần tham chiếu UnityEngine.ImageConversionModule.
using System.IO;
using UnityEngine;

public static class CreditMau {
    internal static BepInEx.Logging.ManualLogSource L;
    internal static string ThuMuc;   // <game>/BepInEx/VietHoa
        // Credit (GĐ11) — ẢNH CHUẨN của Kính Lúp: BepInEx/VietHoa/credit/credit_kinhlup.png (1080×320)
        //   góc dưới trái màn tiêu đề, chỉ hiện khi menu tiêu đề đã hiện
        //   trỏ chuột: viền sáng + banner nhích to + icon nhân vật nảy to, lắc nhẹ; nhấn: mở trang Facebook
        internal const string LINK_FB = "https://web.facebook.com/KinhLupNe";
        const float CREDIT_RONG = 660f;                                         // độ rộng hiển thị (đơn vị canvas)
        static readonly Rect CREDIT_ICON = new Rect(784f, 47f, 273f, 226f);     // ô icon trong ảnh (px, gốc dưới trái)
        static Texture2D _texCredit;
        static Texture2D AnhCredit()
        {
            if (_texCredit != null) return _texCredit;
            string f = Path.Combine(Path.Combine(ThuMuc, "credit"), "credit_kinhlup.png");
            if (!File.Exists(f)) { L.LogWarning("[Credit] thiếu ảnh " + f); return null; }
            var tex = new Texture2D(2, 2, TextureFormat.RGBA32, true);
            if (!ImageConversion.LoadImage(tex, File.ReadAllBytes(f))) { L.LogWarning("[Credit] không đọc được ảnh"); return null; }
            tex.name = "VietHoa_CreditAnh"; tex.filterMode = FilterMode.Trilinear; tex.wrapMode = TextureWrapMode.Clamp; tex.anisoLevel = 4;
            UnityEngine.Object.DontDestroyOnLoad(tex);
            _texCredit = tex; return tex;
        }
        static void VeCredit(Transform buttons)
        {
            var canvas = buttons.GetComponentInParent<Canvas>();
            if (canvas == null) return;
            var root = canvas.rootCanvas.transform;
            var daCo = root.Find("VietHoa_Credit");
            if (daCo != null) { bool hien = buttons.gameObject.activeInHierarchy; if (daCo.gameObject.activeSelf != hien) daCo.gameObject.SetActive(hien); return; }   // chỉ hiện khi menu tiêu đề đã hiện (không hiện trong lúc chạy logo)
            var tex = AnhCredit(); if (tex == null) return;
            float tl = CREDIT_RONG / tex.width;
            var kt = new Vector2(CREDIT_RONG, tex.height * tl);

            var khung = new GameObject("VietHoa_Credit", typeof(RectTransform));
            khung.transform.SetParent(root, false);
            var rt = khung.GetComponent<RectTransform>();
            rt.anchorMin = rt.anchorMax = new Vector2(0f, 0f); rt.pivot = new Vector2(0.5f, 0.5f);
            rt.sizeDelta = kt; rt.anchoredPosition = new Vector2(200f + kt.x / 2f, 12f + kt.y / 2f);

            // viền sáng phía sau (hiện khi trỏ chuột)
            var vien = new GameObject("VienSang", typeof(RectTransform)); vien.transform.SetParent(khung.transform, false);
            var rtv = vien.GetComponent<RectTransform>(); rtv.anchorMin = Vector2.zero; rtv.anchorMax = Vector2.one; rtv.sizeDelta = new Vector2(30f, 30f); rtv.anchoredPosition = Vector2.zero;
            var anhVien = vien.AddComponent<UnityEngine.UI.Image>();
            anhVien.sprite = Resources.GetBuiltinResource<Sprite>("UI/Skin/UISprite.psd"); anhVien.type = UnityEngine.UI.Image.Type.Sliced;
            anhVien.color = new Color(0.07f, 0.79f, 0.70f, 0f); anhVien.raycastTarget = false;

            var banner = new GameObject("Banner", typeof(RectTransform)); banner.transform.SetParent(khung.transform, false);
            var rtb = banner.GetComponent<RectTransform>(); rtb.anchorMin = Vector2.zero; rtb.anchorMax = Vector2.one; rtb.sizeDelta = Vector2.zero; rtb.anchoredPosition = Vector2.zero;
            var anhB = banner.AddComponent<UnityEngine.UI.Image>();
            anhB.sprite = Sprite.Create(tex, new Rect(0, 0, tex.width, tex.height), new Vector2(0.5f, 0.5f), 100f);
            anhB.raycastTarget = true;   // cả banner nhận chuột

            // icon nhân vật: cắt từ chính ảnh, đè đúng chỗ → phóng to/lắc riêng được
            var ic = new GameObject("IconNhanVat", typeof(RectTransform)); ic.transform.SetParent(khung.transform, false);
            var rti = ic.GetComponent<RectTransform>();
            rti.anchorMin = rti.anchorMax = new Vector2(0f, 0f); rti.pivot = new Vector2(0.5f, 0.5f);
            rti.sizeDelta = CREDIT_ICON.size * tl; rti.anchoredPosition = CREDIT_ICON.center * tl;
            var anhI = ic.AddComponent<UnityEngine.UI.Image>();
            anhI.sprite = Sprite.Create(tex, CREDIT_ICON, new Vector2(0.5f, 0.5f), 100f); anhI.raycastTarget = false;

            var nut = khung.AddComponent<VietHoaCreditNut>();
            nut.vien = anhVien; nut.icon = rti;
            khung.transform.SetAsLastSibling();
            khung.SetActive(buttons.gameObject.activeInHierarchy);
        }
}

    // Credit ảnh: trỏ chuột → viền sáng + banner nhích to + icon nhân vật nảy to, lắc nhẹ; nhấn → mở Facebook
    public class VietHoaCreditNut : MonoBehaviour, UnityEngine.EventSystems.IPointerEnterHandler, UnityEngine.EventSystems.IPointerExitHandler, UnityEngine.EventSystems.IPointerClickHandler
    {
        public UnityEngine.UI.Image vien; public RectTransform icon;
        bool tro; float t;
        public void OnPointerEnter(UnityEngine.EventSystems.PointerEventData e) { tro = true; }
        public void OnPointerExit(UnityEngine.EventSystems.PointerEventData e) { tro = false; }
        public void OnPointerClick(UnityEngine.EventSystems.PointerEventData e)
        {
            CreditMau.L?.LogInfo("[Credit] mở " + CreditMau.LINK_FB);
            Application.OpenURL(CreditMau.LINK_FB);
        }
        void Update()
        {
            float dt = Time.unscaledDeltaTime, k = Mathf.Clamp01(dt * 12f);
            t = tro ? t + dt : 0f;
            transform.localScale = Vector3.Lerp(transform.localScale, tro ? new Vector3(1.04f, 1.04f, 1f) : Vector3.one, k);
            if (vien != null) { var c = vien.color; c.a = Mathf.Lerp(c.a, tro ? 0.75f + 0.25f * Mathf.Sin(t * 5f) : 0f, k); vien.color = c; }
            if (icon != null)
            {
                float sc = tro ? 1.16f + 0.04f * Mathf.Sin(t * 7f) : 1f;
                icon.localScale = Vector3.Lerp(icon.localScale, new Vector3(sc, sc, 1f), k);
                icon.localRotation = Quaternion.Slerp(icon.localRotation, Quaternion.Euler(0f, 0f, tro ? 5f * Mathf.Sin(t * 4.5f) : 0f), k);
            }
        }
    }
