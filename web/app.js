const talepMetni = document.getElementById("talepMetni");
const sayac = document.getElementById("sayac");
const gonderBtn = document.getElementById("gonderBtn");
const btnMetin = gonderBtn.querySelector(".btn-metin");
const yukleyici = gonderBtn.querySelector(".yukleyici");
const temizleBtn = document.getElementById("temizleBtn");
const kopyalaBtn = document.getElementById("kopyalaBtn");
const durumEl = document.getElementById("durum");
const durumMetni = document.getElementById("durumMetni");
const hataKutusu = document.getElementById("hataKutusu");
const sonucKutusu = document.getElementById("sonucKutusu");
const aciKutu = document.querySelector(".aci-kutu");

function sayacGuncelle() {
  sayac.textContent = `${talepMetni.value.length} / 1500`;
}

async function saglikKontrol() {
  try {
    const r = await fetch("/api/saglik");
    if (!r.ok) throw new Error("Servis hazır değil");
    const veri = await r.json();
    durumMetni.textContent = `Çevrimiçi · ${veri.model}`;
    durumEl.className = "durum ok";
  } catch {
    durumMetni.textContent = "API bağlantısı yok";
    durumEl.className = "durum hata-durum";
  }
}

talepMetni.addEventListener("input", sayacGuncelle);

document.querySelectorAll(".cip").forEach((cip) => {
  cip.addEventListener("click", () => {
    talepMetni.value = cip.dataset.ornek;
    sayacGuncelle();
    talepMetni.focus();
  });
});

temizleBtn.addEventListener("click", () => {
  talepMetni.value = "";
  sayacGuncelle();
  hataKutusu.classList.add("gizli");
  sonucKutusu.classList.add("gizli");
  talepMetni.focus();
});

kopyalaBtn.addEventListener("click", async () => {
  const metin = document.getElementById("sonucYanit").textContent;
  try {
    await navigator.clipboard.writeText(metin);
    kopyalaBtn.textContent = "Kopyalandı ✓";
    setTimeout(() => (kopyalaBtn.textContent = "Kopyala"), 1600);
  } catch {
    kopyalaBtn.textContent = "Seçip kopyalayın";
    setTimeout(() => (kopyalaBtn.textContent = "Kopyala"), 1600);
  }
});

gonderBtn.addEventListener("click", async () => {
  const metin = talepMetni.value.trim();
  hataKutusu.classList.add("gizli");
  sonucKutusu.classList.add("gizli");

  if (metin.length < 5) {
    hataKutusu.textContent = "Lütfen en az 5 karakterlik bir müşteri talebi yazın.";
    hataKutusu.classList.remove("gizli");
    return;
  }

  gonderBtn.disabled = true;
  btnMetin.textContent = "Analiz ediliyor...";
  yukleyici.classList.remove("gizli");

  try {
    const r = await fetch("/api/sor", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ metin }),
    });
    const veri = await r.json();
    if (!r.ok) {
      throw new Error(veri.detail || "Beklenmeyen bir hata oluştu.");
    }

    document.getElementById("sonucKategori").textContent = veri.sonuc.kategori;
    const aciliyetEl = document.getElementById("sonucAciliyet");
    aciliyetEl.textContent = veri.sonuc.aciliyet;
    aciliyetEl.className = "aciliyet";
    aciKutu.className = "etiket-kutu aci-kutu";

    if (veri.sonuc.aciliyet === "Yüksek") {
      aciliyetEl.classList.add("yuksek");
      aciKutu.classList.add("yuksek-bg");
    } else if (veri.sonuc.aciliyet === "Orta") {
      aciliyetEl.classList.add("orta");
      aciKutu.classList.add("orta-bg");
    } else {
      aciliyetEl.classList.add("dusuk");
      aciKutu.classList.add("dusuk-bg");
    }

    document.getElementById("sonucYanit").textContent = veri.sonuc.yanit_taslagi;
    document.getElementById("sonucOlcumRozet").textContent = `${veri.olcum.sure_sn} sn`;
    document.getElementById("sonucOlcum").textContent =
      `Hız: ${veri.olcum.token_s} token/s · Üretilen: ${veri.olcum.uretilen_token} token`;
    sonucKutusu.classList.remove("gizli");
  } catch (err) {
    hataKutusu.textContent = `Hata: ${err.message}`;
    hataKutusu.classList.remove("gizli");
  } finally {
    gonderBtn.disabled = false;
    btnMetin.textContent = "Talebi Analiz Et";
    yukleyici.classList.add("gizli");
  }
});

saglikKontrol();