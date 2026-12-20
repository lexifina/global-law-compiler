import Bands
open Shared
#print axioms Shared.band_exact
-- pair 0 86a901691ce9f6185c467d0fa962bb7912b663bb87f8fb089ae006f621bb233b
example : let a : Side := ⟨1,1900,2026,2026,true,18⟩
          let b : Side := ⟨1,1900,2005,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨1,1900,2026,2026,true,18⟩ ⟨1,1900,2005,2026,true,21⟩
-- pair 1 ef6c52611aff610df367408f73743532e27572fd5c3a76feea0b42a42f92fbcb
example : let a : Side := ⟨1,1900,2026,2026,true,18⟩
          let b : Side := ⟨2,1900,2026,2026,false,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨1,1900,2026,2026,true,18⟩ ⟨2,1900,2026,2026,false,18⟩
-- pair 2 6caf8de0322b26d5e95a36d987d1fc79a9bce02f266073e4ba816174579d14f7
example : let a : Side := ⟨1,1900,2026,2026,true,18⟩
          let b : Side := ⟨1,1900,2026,2026,false,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨1,1900,2026,2026,true,18⟩ ⟨1,1900,2026,2026,false,18⟩
-- pair 3 17b4d8773bffe7cb92ea860585e106812392e0b31f4d8340e06af8668018c2ac
example : let a : Side := ⟨0,1900,2025,2026,false,18⟩
          let b : Side := ⟨0,1900,2025,2026,false,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1900,2025,2026,false,18⟩ ⟨0,1900,2025,2026,false,21⟩
-- pair 4 0eaccbef89bd323ff0a9df3510790507a88431a49943a96adf3b97c6843348c6
example : let a : Side := ⟨0,1900,2025,2026,false,18⟩
          let b : Side := ⟨1,1900,2025,2026,false,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1900,2025,2026,false,18⟩ ⟨1,1900,2025,2026,false,21⟩
-- pair 5 1be25eccfb5a87a0fd73d73ac0872e4a83a627784fcf37a2d678ef6bfcdb68b7
example : let a : Side := ⟨0,1900,2025,2026,false,18⟩
          let b : Side := ⟨0,1900,2025,2026,false,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1900,2025,2026,false,18⟩ ⟨0,1900,2025,2026,false,18⟩
-- pair 6 a6de1eb35dfc4ed888f74d95b530d76bd57e56ebe942806f27b1c1d034fb92e3
example : let a : Side := ⟨0,1900,2025,2026,false,18⟩
          let b : Side := ⟨0,1900,2026,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1900,2025,2026,false,18⟩ ⟨0,1900,2026,2026,true,18⟩
-- pair 7 1cee324691bdf1fac955275a5af2919642df976c001f0bd713290e8e49ec037c
example : let a : Side := ⟨0,1900,2025,2026,false,18⟩
          let b : Side := ⟨0,1900,2004,2026,false,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1900,2025,2026,false,18⟩ ⟨0,1900,2004,2026,false,21⟩
-- pair 8 645e8c5b85699ec7899be6a9da239e165950ae3504065bc89be445b1a296322f
example : let a : Side := ⟨0,1900,2025,2026,false,18⟩
          let b : Side := ⟨0,2026,2025,2026,false,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1900,2025,2026,false,18⟩ ⟨0,2026,2025,2026,false,21⟩
-- pair 9 2e8f9227a7e3a223de2c14a0d579005950958f6fb37f21e19a76bc6342797dd5
example : let a : Side := ⟨0,1904,1904,2026,false,18⟩
          let b : Side := ⟨0,1904,1904,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1904,1904,2026,false,18⟩ ⟨0,1904,1904,2026,true,18⟩
-- pair 10 72f63e451683baf9654ffaf0fe1290dfecc162f72ae0515678a8e4f315f9efae
example : let a : Side := ⟨0,1904,1904,2026,true,18⟩
          let b : Side := ⟨0,1904,1904,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1904,1904,2026,true,18⟩ ⟨0,1904,1904,2026,true,21⟩
-- pair 11 232e53f1535789f2fa03d9482c06a6acdee55513049b6865d949d99d1dc5dd5f
example : let a : Side := ⟨0,1908,1908,2026,false,18⟩
          let b : Side := ⟨0,1908,1908,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1908,1908,2026,false,18⟩ ⟨0,1908,1908,2026,true,18⟩
-- pair 12 eb4cbf3011c2bfec6f7c9c1f49aa136ba1c9d6c639af5aa94415cdeea64eae56
example : let a : Side := ⟨0,1908,1908,2026,true,18⟩
          let b : Side := ⟨0,1908,1908,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1908,1908,2026,true,18⟩ ⟨0,1908,1908,2026,true,21⟩
-- pair 13 c12e7f64907c373805fe9fa445fb2d6d12be262dbf95bb6b8e3244844ec9044e
example : let a : Side := ⟨0,1912,1912,2026,false,18⟩
          let b : Side := ⟨0,1912,1912,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1912,1912,2026,false,18⟩ ⟨0,1912,1912,2026,true,18⟩
-- pair 14 86c7d6058d8b9ebfab64cea9f93ff398c462f2829c6048ceed059761fd7676b6
example : let a : Side := ⟨0,1912,1912,2026,true,18⟩
          let b : Side := ⟨0,1912,1912,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1912,1912,2026,true,18⟩ ⟨0,1912,1912,2026,true,21⟩
-- pair 15 cdfe852f25be37451dc589c2f113884d711624f108236f50f476e5b81dfe99be
example : let a : Side := ⟨0,1916,1916,2026,false,18⟩
          let b : Side := ⟨0,1916,1916,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1916,1916,2026,false,18⟩ ⟨0,1916,1916,2026,true,18⟩
-- pair 16 61b88083704c8d229791fdb9050ede15e8c893971f8c0f69c5d6041fcb8f1850
example : let a : Side := ⟨0,1916,1916,2026,true,18⟩
          let b : Side := ⟨0,1916,1916,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1916,1916,2026,true,18⟩ ⟨0,1916,1916,2026,true,21⟩
-- pair 17 8410f867e1cbe41a0c162e1668ba338d64d2ffd84211bb9c279e4a044bfcb5d3
example : let a : Side := ⟨0,1920,1920,2026,false,18⟩
          let b : Side := ⟨0,1920,1920,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1920,1920,2026,false,18⟩ ⟨0,1920,1920,2026,true,18⟩
-- pair 18 9b8d4f11e02b0e551b0b48c804ab899a99eda2ce2ded9219faf01ca343bbf808
example : let a : Side := ⟨0,1920,1920,2026,true,18⟩
          let b : Side := ⟨0,1920,1920,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1920,1920,2026,true,18⟩ ⟨0,1920,1920,2026,true,21⟩
-- pair 19 f4d05224f8e3aae743def341111687f958bdfc4c2d49fbb0f750208a340bfa30
example : let a : Side := ⟨0,1924,1924,2026,false,18⟩
          let b : Side := ⟨0,1924,1924,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1924,1924,2026,false,18⟩ ⟨0,1924,1924,2026,true,18⟩
-- pair 20 814c9684eb756f802716c87d07e2874ef98f547f8d3f9c6170e3de10e8691735
example : let a : Side := ⟨0,1924,1924,2026,true,18⟩
          let b : Side := ⟨0,1924,1924,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1924,1924,2026,true,18⟩ ⟨0,1924,1924,2026,true,21⟩
-- pair 21 e3e3070aa128b0a7f1974cde27201654e2a7b5bc951a28482a7d95f52bf49a26
example : let a : Side := ⟨0,1928,1928,2026,false,18⟩
          let b : Side := ⟨0,1928,1928,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1928,1928,2026,false,18⟩ ⟨0,1928,1928,2026,true,18⟩
-- pair 22 04297587de14aa2a7826b98835d0f36d823568f6291f3b4b61af656cb206be15
example : let a : Side := ⟨0,1928,1928,2026,true,18⟩
          let b : Side := ⟨0,1928,1928,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1928,1928,2026,true,18⟩ ⟨0,1928,1928,2026,true,21⟩
-- pair 23 1c2f24ce794db8a3d79bd1a8e1900db1b8916b27e932416051b18d2bcb38f3a8
example : let a : Side := ⟨0,1932,1932,2026,false,18⟩
          let b : Side := ⟨0,1932,1932,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1932,1932,2026,false,18⟩ ⟨0,1932,1932,2026,true,18⟩
-- pair 24 ffb5938885c96af5c97d7c6ad7ad5adde152d9589fe723c2217d03f38aac659e
example : let a : Side := ⟨0,1932,1932,2026,true,18⟩
          let b : Side := ⟨0,1932,1932,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1932,1932,2026,true,18⟩ ⟨0,1932,1932,2026,true,21⟩
-- pair 25 eed06318a94872f8fa7eb42edeac36d1e1da23e2f444483ee6af62948eee8297
example : let a : Side := ⟨0,1936,1936,2026,false,18⟩
          let b : Side := ⟨0,1936,1936,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1936,1936,2026,false,18⟩ ⟨0,1936,1936,2026,true,18⟩
-- pair 26 1de4b8c853b9205566fce945998e83767b526454d0104ff170ac59dfda6a783f
example : let a : Side := ⟨0,1936,1936,2026,true,18⟩
          let b : Side := ⟨0,1936,1936,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1936,1936,2026,true,18⟩ ⟨0,1936,1936,2026,true,21⟩
-- pair 27 36f0024333d6a97ad8a1ec6de6cbdc9d1521d7635fcd6fa4dac6ac86920d171c
example : let a : Side := ⟨0,1940,1940,2026,false,18⟩
          let b : Side := ⟨0,1940,1940,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1940,1940,2026,false,18⟩ ⟨0,1940,1940,2026,true,18⟩
-- pair 28 0280ef694cd0e21880f6db9d12d89a26eb97794ec087426bc98363301b013e01
example : let a : Side := ⟨0,1940,1940,2026,true,18⟩
          let b : Side := ⟨0,1940,1940,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1940,1940,2026,true,18⟩ ⟨0,1940,1940,2026,true,21⟩
-- pair 29 bdb28af6aa6daae2db6bf0ed011dd4017bdf1454f761ab9dd0c0826ae2cc9c8a
example : let a : Side := ⟨0,1944,1944,2026,false,18⟩
          let b : Side := ⟨0,1944,1944,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1944,1944,2026,false,18⟩ ⟨0,1944,1944,2026,true,18⟩
-- pair 30 28dc3e06b4362bdafd46c35f455f60ae37609f3be1a5febd9ae3104bd1c6a151
example : let a : Side := ⟨0,1944,1944,2026,true,18⟩
          let b : Side := ⟨0,1944,1944,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1944,1944,2026,true,18⟩ ⟨0,1944,1944,2026,true,21⟩
-- pair 31 8526a024c84b6bdba59b70a2b335d36ab90a84d7077b1672f51234e866c33917
example : let a : Side := ⟨0,1948,1948,2026,false,18⟩
          let b : Side := ⟨0,1948,1948,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1948,1948,2026,false,18⟩ ⟨0,1948,1948,2026,true,18⟩
-- pair 32 50e10cde15895fe50c027986f13a7ef0c64b156b4da7f9ca9dc282e8717e19e7
example : let a : Side := ⟨0,1948,1948,2026,true,18⟩
          let b : Side := ⟨0,1948,1948,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1948,1948,2026,true,18⟩ ⟨0,1948,1948,2026,true,21⟩
-- pair 33 eba09b202cf4b367ac13dc9334355ffa1dea8d6d9962cade1899493026c2adc3
example : let a : Side := ⟨0,1952,1952,2026,false,18⟩
          let b : Side := ⟨0,1952,1952,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1952,1952,2026,false,18⟩ ⟨0,1952,1952,2026,true,18⟩
-- pair 34 e39e4ece5dfa71f9451b1daa89b1e7ebc0a33b3d6598c90e7076ff7faa64185c
example : let a : Side := ⟨0,1952,1952,2026,true,18⟩
          let b : Side := ⟨0,1952,1952,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1952,1952,2026,true,18⟩ ⟨0,1952,1952,2026,true,21⟩
-- pair 35 19ba72c7a42726cee075f0fcb103b36051afef5bdc54e371a2a91ae6ec74a9bc
example : let a : Side := ⟨0,1956,1956,2026,false,18⟩
          let b : Side := ⟨0,1956,1956,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1956,1956,2026,false,18⟩ ⟨0,1956,1956,2026,true,18⟩
-- pair 36 b8ec163cb783d2ce9efbffcc471dd6640e8f6d882fb65caa8fb3b30af5c645f1
example : let a : Side := ⟨0,1956,1956,2026,true,18⟩
          let b : Side := ⟨0,1956,1956,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1956,1956,2026,true,18⟩ ⟨0,1956,1956,2026,true,21⟩
-- pair 37 a1efc034652d5bf141818a16c7d10175f44271dda61db0ed374f1b69d1510f27
example : let a : Side := ⟨0,1960,1960,2026,false,18⟩
          let b : Side := ⟨0,1960,1960,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1960,1960,2026,false,18⟩ ⟨0,1960,1960,2026,true,18⟩
-- pair 38 61114b9297357118b518de04e50d1585e4a8a5cff536c748333e74ddd07041b3
example : let a : Side := ⟨0,1960,1960,2026,true,18⟩
          let b : Side := ⟨0,1960,1960,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1960,1960,2026,true,18⟩ ⟨0,1960,1960,2026,true,21⟩
-- pair 39 d2d49e2d1169e6f9ae2001ee646c4c09e19dcf0e8313469ef68df93c98e0e636
example : let a : Side := ⟨0,1964,1964,2026,false,18⟩
          let b : Side := ⟨0,1964,1964,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1964,1964,2026,false,18⟩ ⟨0,1964,1964,2026,true,18⟩
-- pair 40 596d9ad97ffcd8f5ca59713baf2b9c9a1360d6e472623eeece3b8ef3570418f1
example : let a : Side := ⟨0,1964,1964,2026,true,18⟩
          let b : Side := ⟨0,1964,1964,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1964,1964,2026,true,18⟩ ⟨0,1964,1964,2026,true,21⟩
-- pair 41 4e9da6c9fdcd50970ae7d14167ffdca3cd93c52dd69158d6218300b1f8c73d6c
example : let a : Side := ⟨0,1968,1968,2026,false,18⟩
          let b : Side := ⟨0,1968,1968,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1968,1968,2026,false,18⟩ ⟨0,1968,1968,2026,true,18⟩
-- pair 42 cffc534419352df777a81136730e1fad25f5b3f1a897c9902df46c6240add32e
example : let a : Side := ⟨0,1968,1968,2026,true,18⟩
          let b : Side := ⟨0,1968,1968,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1968,1968,2026,true,18⟩ ⟨0,1968,1968,2026,true,21⟩
-- pair 43 55439d74991a0fc1ec71383e5879006f1e99368c2ffa74832a4cea6cc264a798
example : let a : Side := ⟨0,1972,1972,2026,false,18⟩
          let b : Side := ⟨0,1972,1972,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1972,1972,2026,false,18⟩ ⟨0,1972,1972,2026,true,18⟩
-- pair 44 1d6d96a20759e4139556c98accd974783fec3d3c9889517258d0fe716abc26d9
example : let a : Side := ⟨0,1972,1972,2026,true,18⟩
          let b : Side := ⟨0,1972,1972,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1972,1972,2026,true,18⟩ ⟨0,1972,1972,2026,true,21⟩
-- pair 45 d8eb9835edf776d49c36ae5b3c631fa9845ed205c8eafa85b4e18abc7d7e5a1b
example : let a : Side := ⟨0,1976,1976,2026,false,18⟩
          let b : Side := ⟨0,1976,1976,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1976,1976,2026,false,18⟩ ⟨0,1976,1976,2026,true,18⟩
-- pair 46 6b4548a1f432a0f75b1de5787a9bb990832e326aa9a21725a89ef9f18273b13d
example : let a : Side := ⟨0,1976,1976,2026,true,18⟩
          let b : Side := ⟨0,1976,1976,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1976,1976,2026,true,18⟩ ⟨0,1976,1976,2026,true,21⟩
-- pair 47 1564c3de5d786bbc018820e79ba363d701c3e492f05a9f24508e0e9205562bbe
example : let a : Side := ⟨0,1980,1980,2026,false,18⟩
          let b : Side := ⟨0,1980,1980,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1980,1980,2026,false,18⟩ ⟨0,1980,1980,2026,true,18⟩
-- pair 48 94529aeb339ea90798dc32bd00f6105b0cb610e44039ec20b71b0af0467c8c9e
example : let a : Side := ⟨0,1980,1980,2026,true,18⟩
          let b : Side := ⟨0,1980,1980,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1980,1980,2026,true,18⟩ ⟨0,1980,1980,2026,true,21⟩
-- pair 49 77d1917c9460eb35b845b46dbdfdc3ad700a2fa811e59884085e0633dc708160
example : let a : Side := ⟨0,1984,1984,2026,false,18⟩
          let b : Side := ⟨0,1984,1984,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1984,1984,2026,false,18⟩ ⟨0,1984,1984,2026,true,18⟩
-- pair 50 c2217e4d1b294236fbff4a59b1f88cdc86bc5d36c0581dc0c79646b89c82fe6d
example : let a : Side := ⟨0,1984,1984,2026,true,18⟩
          let b : Side := ⟨0,1984,1984,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1984,1984,2026,true,18⟩ ⟨0,1984,1984,2026,true,21⟩
-- pair 51 cac0e9c19e1eda6794578463815637b99e53f0d6cab405713e2366e665f28c44
example : let a : Side := ⟨0,1988,1988,2026,false,18⟩
          let b : Side := ⟨0,1988,1988,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1988,1988,2026,false,18⟩ ⟨0,1988,1988,2026,true,18⟩
-- pair 52 2637daf974614b3ab5e4a898b65a656fc1d0b9a91db82817ee2d1f23a46b3976
example : let a : Side := ⟨0,1988,1988,2026,true,18⟩
          let b : Side := ⟨0,1988,1988,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1988,1988,2026,true,18⟩ ⟨0,1988,1988,2026,true,21⟩
-- pair 53 7eac77ba5e8f02ec9d3fb391639412647af8fb1b4c14925c573a4d6c1366f9fa
example : let a : Side := ⟨0,1992,1992,2026,false,18⟩
          let b : Side := ⟨0,1992,1992,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1992,1992,2026,false,18⟩ ⟨0,1992,1992,2026,true,18⟩
-- pair 54 c26a0b45b9590e1e6e241570931f9296cdbe422099560f830f9c3e1ee87dfe28
example : let a : Side := ⟨0,1992,1992,2026,true,18⟩
          let b : Side := ⟨0,1992,1992,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1992,1992,2026,true,18⟩ ⟨0,1992,1992,2026,true,21⟩
-- pair 55 e5affdf925a64f98b8b6cb38a53c5f15800dc5042e6f94b95a3a55647b295e11
example : let a : Side := ⟨0,1996,1996,2026,false,18⟩
          let b : Side := ⟨0,1996,1996,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1996,1996,2026,false,18⟩ ⟨0,1996,1996,2026,true,18⟩
-- pair 56 64ea69411f3096808f620d9061fbd7e2d3c2ea558b7e30d315d485902ccb592c
example : let a : Side := ⟨0,1996,1996,2026,true,18⟩
          let b : Side := ⟨0,1996,1996,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,1996,1996,2026,true,18⟩ ⟨0,1996,1996,2026,true,21⟩
-- pair 57 5593a5b6c20d35ecde4198d137854c6a25916a569d4874219ecdd9b9f75d7fe5
example : let a : Side := ⟨0,2000,2000,2026,false,18⟩
          let b : Side := ⟨0,2000,2000,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2000,2000,2026,false,18⟩ ⟨0,2000,2000,2026,true,18⟩
-- pair 58 14da3b12b65921ab66997e507497c0e2698ba2c0bdabc149a0e4f54236310ebc
example : let a : Side := ⟨0,2000,2000,2026,true,18⟩
          let b : Side := ⟨0,2000,2000,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2000,2000,2026,true,18⟩ ⟨0,2000,2000,2026,true,21⟩
-- pair 59 b0d089c984e5c3f662cc957e80b1503a9f52fec77502866c232b4f6c5b45362d
example : let a : Side := ⟨0,2004,2004,2026,false,18⟩
          let b : Side := ⟨0,2004,2004,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2004,2004,2026,false,18⟩ ⟨0,2004,2004,2026,true,18⟩
-- pair 60 76158ee1589fdaa23254c153e142b42c52fdfd0d8896988eaf1c03fe31ba487c
example : let a : Side := ⟨0,2004,2004,2026,true,18⟩
          let b : Side := ⟨0,2004,2004,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2004,2004,2026,true,18⟩ ⟨0,2004,2004,2026,true,21⟩
-- pair 61 371bfa4ad145e9ebade0a49b731a77099f404d57fc5e1a7bbbcc65435f6aa6e7
example : let a : Side := ⟨0,2008,2008,2026,false,18⟩
          let b : Side := ⟨0,2008,2008,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2008,2008,2026,false,18⟩ ⟨0,2008,2008,2026,true,18⟩
-- pair 62 02288287300ac3a6810d6e9d3eb75df2b4c830919b8d26579a7ee261e8241ebb
example : let a : Side := ⟨0,2008,2008,2026,true,18⟩
          let b : Side := ⟨0,2008,2008,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2008,2008,2026,true,18⟩ ⟨0,2008,2008,2026,true,21⟩
-- pair 63 c2828b98f62f375bac799a702eab988c029aac00d563af99533bec5d052cbf89
example : let a : Side := ⟨0,2012,2012,2026,false,18⟩
          let b : Side := ⟨0,2012,2012,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2012,2012,2026,false,18⟩ ⟨0,2012,2012,2026,true,18⟩
-- pair 64 ce64f191be6de7dc4abc33ee741194b5b147ea339df1a18d2e8c330167795d6e
example : let a : Side := ⟨0,2012,2012,2026,true,18⟩
          let b : Side := ⟨0,2012,2012,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2012,2012,2026,true,18⟩ ⟨0,2012,2012,2026,true,21⟩
-- pair 65 736c51469f2ca63950c4f8a17397cface0c8dd8e9e082acd591e5d9d7b1ee3e4
example : let a : Side := ⟨0,2016,2016,2026,false,18⟩
          let b : Side := ⟨0,2016,2016,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2016,2016,2026,false,18⟩ ⟨0,2016,2016,2026,true,18⟩
-- pair 66 4b7d41f9e6360b75a2e18e67705be0936f7d563a417609f49d4a822af1e56f02
example : let a : Side := ⟨0,2016,2016,2026,true,18⟩
          let b : Side := ⟨0,2016,2016,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2016,2016,2026,true,18⟩ ⟨0,2016,2016,2026,true,21⟩
-- pair 67 341671b6f77af81d09c179b99c7e2f3120cbf39ae8066ae4f1db099f5d6258dc
example : let a : Side := ⟨0,2020,2020,2026,false,18⟩
          let b : Side := ⟨0,2020,2020,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2020,2020,2026,false,18⟩ ⟨0,2020,2020,2026,true,18⟩
-- pair 68 050a7b6cc40cd2c7c5ec6f81b7151dafe8c22bba41e0196e5055744f21f847a7
example : let a : Side := ⟨0,2020,2020,2026,true,18⟩
          let b : Side := ⟨0,2020,2020,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2020,2020,2026,true,18⟩ ⟨0,2020,2020,2026,true,21⟩
-- pair 69 4974d0a9c264591a0782ad2afc429c42e2b0421dd53fa77f89f5613fa63d9af8
example : let a : Side := ⟨0,2024,2024,2026,false,18⟩
          let b : Side := ⟨0,2024,2024,2026,true,18⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2024,2024,2026,false,18⟩ ⟨0,2024,2024,2026,true,18⟩
-- pair 70 92d35afb5fa059d0072c90b311306b753dfef752c94dd4761280d44685b12bcf
example : let a : Side := ⟨0,2024,2024,2026,true,18⟩
          let b : Side := ⟨0,2024,2024,2026,true,21⟩
          ∀ p q out, band a b p q = out ↔
          let holdsAt := fun k x => applicable a k x ∧ applicable b k x ∧
            (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
          match out with
          | none => ¬ ∃ k x, holdsAt k x
          | some (l,h) => l ≤ h ∧ ∀ k x, holdsAt k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h :=
  @Shared.band_exact ⟨0,2024,2024,2026,true,18⟩ ⟨0,2024,2024,2026,true,21⟩
