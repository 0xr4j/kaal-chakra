# कालचक्र　·　Kaal Chakra

[**Open the live reader**](https://0xr4j.github.io/kaal-chakra/)　·　[Timeline](https://0xr4j.github.io/kaal-chakra/#time)　·　[Twelve volumes](https://0xr4j.github.io/kaal-chakra/#volumes)

**A manuscript library of Hindu traditions**　/　Project author [Raj Jha](https://github.com/0xr4j)

[Browse 44 manuscripts](CATALOGUE.md)　·　[Dated copies](CATALOGUE.md#dated-copies)　·　[Source policy](SOURCES.md)

Open a manuscript, find its shelfmark and follow the folio back to the library that preserves its image. This collection begins with 44 handwritten witnesses in Sanskrit and Bengali. The dates belong to the individual copies.

## What counts as knowledge?

> प्रमाकरणं प्रमाणम्
>
> *pramākaraṇaṃ pramāṇam*
>
> यथार्थ ज्ञान का साधन प्रमाण है।
>
> A means of valid cognition is a pramāṇa.

Find the words on the [upper leaf, line 7](plates/0239fa37-ebef-4a2d-8149-67142f52a426.jpg) of the [1805 Vedāntaparibhāṣā](https://digitalcollections.library.upenn.edu/items/b019afec-e971-46a7-ad6d-289fe297ffb2). Now turn to [Tattvasamāsa, lower leaf, line 6](plates/994f6cb1-cc47-4a29-8b24-99947691175b.jpg). One passage defines a means of knowledge. The other counts how many there are.

This is a normalized draft reading. The Hindi and English are editorial translations. Ten such excerpts are available. The [first five verses to Agni](https://0xr4j.github.io/kaal-chakra/ms-01.html#agni) expand the first reading on folio 1v. Independent manuscript review is pending.

## Enter the library

Download the repository and open **index.html** in the extracted folder. The reader contains 59 offline images and a complete index of the 2,927 scan positions in the selected records. Other images open through the library online.

| Reading path | Begin here |
|---|---|
| Vedic collections and associated literature | [Ṛgveda and related manuscripts](CATALOGUE.md#vedic-traditions) |
| Upaniṣads | [Māṇḍūkya and other copies](CATALOGUE.md#upaniṣads) |
| Epics | [Rāmāyaṇa, Mahābhārata and Bhagavad Gītā](CATALOGUE.md#itihāsa) |
| Vedānta | [Advaita commentaries](CATALOGUE.md#advaita-vedānta) and [Madhva material](CATALOGUE.md#vedānta-traditions) |
| Other schools | [Nyāya, Vaiśeṣika, Sāṃkhya, Yoga and Mīmāṃsā](CATALOGUE.md#darśana) |
| Purāṇa and Tantra | [Śiva, Skanda, Bhāgavata, Devī and Yoginī manuscripts](CATALOGUE.md#purāṇa--tantra) |

## From the collection

![Ṛgveda, Penn Libraries Ms. Coll. 390 Item 54, folios 1v and 2r](plates/e6651d10-76c1-4324-9fb0-a770a80ee738.jpg)

[Ṛgveda, 1658 · Ms. Coll. 390 Item 54 · Penn Libraries](https://digitalcollections.library.upenn.edu/items/17e62b08-9695-4d46-bd52-1535bf8ceb4c)

## Search and rebuild

Python 3.10 or newer is sufficient. All application logic and design templates are in Python. The generated HTML and CSS let the reader open without a server or JavaScript.

```sh
python catalogue.py advaita
python catalogue.py "Ms. Coll. 390 Item 54"
python catalogue.py --guide
python build.py
python verify.py
```

The long-term goal is a manuscript-by-manuscript library. Complete Vedic recensions, full epic editions, Viśiṣṭādvaita and Dvaita foundational treatises, regional literature and many other traditions remain to be collected. A subject heading indicates an entry point, never complete coverage.
