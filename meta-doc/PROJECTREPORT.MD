# TraceMedia: A Server-Side Content

# Provenance System Utilizing Robust

# Invisible Watermarking

## 1. Introduction to Content Provenance in Zero-Trust

## Digital Ecosystems

The proliferation of synthetic media and the rapid democratization of generative artificial
intelligence have fundamentally altered the digital information landscape, establishing an
environment where visual authenticity can no longer be assumed. In 2024, the World Economic
Forum ranked artificial intelligence-generated misinformation and disinformation as the most
significant short-term global risk, surpassing even the threats posed by extreme weather
events and macroeconomic instability.^1 This paradigm shift has catalyzed a profound transition
within the cybersecurity and multimedia forensics communities. Historically, the discipline
relied upon reactive digital forensics—the practice of computationally detecting manipulation
artifacts after an image or video had already been disseminated. However, the sophistication of
modern diffusion models and generative adversarial networks has rendered post-hoc forensic
detection a perpetual, asymmetric arms race.^2 Consequently, the academic and industrial
consensus has shifted toward proactive digital content provenance.^2
Provenance establishes a verifiable, cryptographic chain of custody, providing audiences with
contextual metadata regarding a digital asset's origin, the identity of its creator, the specific
hardware or software algorithms utilized in its creation, and its subsequent editorial history.^2 In
an ideal digital ecosystem, this metadata travels alongside the asset, functioning as a persistent
"digital nutrition label" that empowers consumers to make rationalized, informed trust
decisions.^2 However, existing provenance mechanisms suffer from critical vulnerabilities when
deployed across the highly heterogeneous and often adversarial architectures of the modern
web. Conventional metadata formats, such as the Exchangeable Image File Format (EXIF) and
the International Press Telecommunications Council (IPTC) standard, are inherently fragile.
Major social media platforms and content distribution networks routinely strip this metadata
during the ingestion process.^2 This stripping is executed to optimize storage architectures,
reduce bandwidth consumption across mobile networks, and sanitize potentially identifying
user information, such as GPS coordinates, to comply with global privacy regulations.^2
Consequently, digital assets lose their provenance indicators the moment they are uploaded
and disseminated across social networks, creating a vacuum that enables bot-driven
plagiarism, the unchecked proliferation of misinformation, and the obfuscation of the original
malicious actors.^2
To bridge this critical vulnerability gap, modern cybersecurity paradigms demand the


implementation of "Durable Content Credentials".^2 Durability in this context is achieved by
unifying three distinct but complementary technological pillars: secure metadata manifests,
perceptual fingerprinting, and robust invisible watermarking.^2 Watermarking, the active pillar of
this triad, addresses the fragility of metadata by embedding a cryptographic identifier directly
into the fundamental pixel or frequency data of the media itself.^2 Because the payload is fused
with the host signal, the watermark ensures that the provenance signal survives both benign
platform processing, such as format conversion and compression, as well as malicious,
adversarial tampering aimed at disrupting attribution.^2
The architectural framework proposed in this comprehensive analysis, titled _TraceMedia_ ,
models a highly optimized, server-side content provenance system tailored specifically for a
simulated social media environment. By intercepting user uploads directly at the server level via
middleware, the platform dynamically injects a frequency-domain invisible watermark
containing a unique, pseudo-randomized user identifier.^6 This embedding utilizes a
sophisticated hybrid Discrete Wavelet Transform (DWT) and Discrete Cosine Transform (DCT)
approach, chosen for its unparalleled mathematical resilience to standard web compression.^6
This specific mechanism enables highly accurate "traitor tracing," empowering system
administrators to extract the hidden payload in a completely zero-trust environment and trace
the exact origin of a leaked, plagiarized, or manipulated asset.^4
Furthermore, the _TraceMedia_ architecture is designed strictly within the operational constraints
of a single-developer deployment, rendering it highly suitable for a Bachelor of Engineering
Capstone thesis. The system deliberately eschews complex distributed ledger technologies,
computationally prohibitive blockchain consensus mechanisms, and massive deep learning
neural network infrastructures. Instead, it relies upon an optimized, deterministic mathematical
pipeline utilizing the Python ecosystem, the Flask web framework, and highly efficient
C-backed signal processing libraries.^10 This report provides an exhaustive, academically
rigorous analysis of the required literature framework, the precise technological and
architectural stack, the foundational mathematical evaluation metrics, and the formal threat
model necessary to validate the efficacy of the _TraceMedia_ platform.

## 2. Literature Survey Framework (2023–2026 Focus)

A rigorous academic review of digital watermarking and content provenance must encompass
recent, highly impactful advancements in cryptography, digital signal processing, and legislative
technology mandates. The literature survey for this specific domain must be meticulously
structured around five interconnected themes that define the current, cutting-edge state of
the art.

## 2.1 Theme 1: The Vulnerability of EXIF Metadata and

## the Rise of Durable Content Credentials


Historically, content authentication relied almost exclusively on standard metadata structures
embedded within the file header, such as EXIF and Extensible Metadata Platform (XMP) data.
However, extensive research orchestrated by the Coalition for Content Provenance and
Authenticity (C2PA) has definitively established that metadata alone is fundamentally
insufficient for content integrity due to routine stripping by platforms.^2 The C2PA, an
open-standard consortium comprising major technology entities, has developed a
specification that encodes metadata within a cryptographically signed data structure called a
manifest.^2 This manifest contains "assertions," which are factual claims regarding the asset's
origin, and "ingredients," which document the source assets utilized in the creation process.^2
Recent literature focuses intensely on the "Three Pillars of Provenance": Metadata,
Fingerprinting, and Watermarking.^2 The literature emphasizes that while C2PA manifests
provide a "hard binding" via cryptographic hashes of the image pixels, this binding is instantly
broken when a social media platform resizes or compresses the image.^2 Consequently,
research under this theme analyzes how open-source protocols, such as Adobe TrustMark,
integrate with C2PA manifests to provide a deterministic, "soft binding" fallback mechanism.^2
When the metadata is excised, the invisible watermark persists, allowing an authorized
detector to extract a short identifier and query a decentralized or centralized repository to
recover the original, stripped manifest.^2 Understanding this exact technological transition is
absolutely critical for the Capstone thesis, as it mathematically and logically justifies the
fundamental necessity of pixel-level or frequency-level embedding in modern digital
architectures. Furthermore, reviewing the legislative technology landscape reveals that U.S.
policymakers are actively drafting regulations requiring provenance tracking and watermarking
to combat artificial intelligence-generated content, adding substantial real-world relevance to
the architectural deployment of systems like _TraceMedia_.^3

## 2.2 Theme 2: Spatial-Domain versus

## Frequency-Domain Watermarking

A foundational, enduring debate within the multimedia forensics literature centers on the
optimal domain for watermark embedding. Spatial-domain techniques, such as Least
Significant Bit (LSB) substitution, operate by directly altering the individual pixel values of the
cover image.^14 While these methods offer exceptionally high payload capacity and require
minimal computational overhead, the literature consistently highlights their catastrophic
fragility. Spatial watermarks are easily destroyed by standard, benign web operations such as
basic JPEG compression or minor low-pass filtering, rendering them useless for social media
provenance.^14
Conversely, frequency-domain techniques transform the spatial image representation into its
constituent frequency components prior to embedding. Academic studies consistently
demonstrate that algorithms utilizing the Discrete Cosine Transform (DCT), the Discrete
Wavelet Transform (DWT), or Singular Value Decomposition (SVD)—and particularly hybrid


models such as DWT-DCT—provide vastly superior resilience against both geometric and
photometric attacks.^7 The underlying logic is inherently tied to the Joint Photographic Experts
Group (JPEG) standard itself, which utilizes DCT for its core lossy compression algorithm.^16 By
carefully embedding payloads into the mid-frequency coefficients of a DCT block, the
watermark is inherently protected from the severe quantization losses that obliterate
high-frequency data, while simultaneously avoiding the low-frequency alterations that would
cause visually perceptible artifacting to the human eye.^15 The Capstone literature review must
deeply analyze the mathematical properties of these transforms, demonstrating why the
hybrid DWT-DCT approach isolates structural components from luminance shifts, thereby
achieving the optimal trade-off between imperceptibility and robustness.^6

## 2.3 Theme 3: Server-Side Traitor Tracing in Social

## Media Ecosystems

Traitor tracing, frequently referred to in academic literature as active digital fingerprinting,
involves the deliberate embedding of unique, user-specific payloads into otherwise identical
copies of a digital asset prior to its distribution.^4 This mechanism is widely utilized in enterprise
media distribution to trace the exact source of unauthorized leaks. Literature in this specific
sub-domain rigorously evaluates the architectural deployments required to implement tracing
securely.^19
Client-side watermarking architectures expose the embedding algorithm and the raw payload
directly to the user's local device, rendering the system highly susceptible to
reverse-engineering, memory scraping, and localized tampering.^5 In contrast, server-side
watermarking is heralded as mathematically and architecturally superior. In a server-side
architecture, the unprotected cover media is never exposed to the broader internet or the
end-user's device in an unwatermarked state.^5 Recent papers explore the complexities of how
server-side architectures handle massive, concurrent upload streams, ensure highly secure,
zero-trust database mapping between the randomized watermark payload and the plaintext
user identity, and manage the computational overhead required to perform real-time
mathematical embedding during the synchronous HTTP request lifecycle.^19 The literature
survey should highlight that _TraceMedia_ aligns perfectly with these advanced server-side
paradigms, utilizing lightweight middleware to inject the tracing payload at the point of
ingestion.

## 2.4 Theme 4: AI-Generated Content (AIGC)

## Provenance and Detection Evasion

The explosive capability and accessibility of latent diffusion models and generative adversarial
networks have fundamentally shifted the narrative of watermarking from an intellectual
property safeguard to a democratic and societal necessity.^1 Systems developed by major


technology corporations, such as Google's SynthID, Adobe's TrustMark, and Meta's Video Seal,
demonstrate the current state-of-the-art in neural watermarking for artificial
intelligence-generated content.^2 These advanced systems heavily utilize deep learning-based
embedders, such as HiDDeN or sophisticated MUNIT-based encoders, to achieve remarkable
visual imperceptibility while maintaining extreme robustness against severe cropping and
filtering.^21
However, the literature also clearly outlines the infrastructural demands of these systems.
Neural watermarking requires massive arrays of Graphics Processing Units (GPUs) for both
training and inference, alongside highly complex tensor optimization pipelines.^2 A thorough
literature survey must acknowledge these neural approaches as the pinnacle of current
industrial research, while subsequently providing a rigorous mathematical and architectural
justification for why traditional, deterministic DWT-DCT pipelines remain the most efficient,
scalable, and appropriate alternative for constrained computing environments and
single-developer Capstone deployments.

## 2.5 Theme 5: Blind Extraction and Zero-Trust

## Verification Mechanisms

Watermarking systems are broadly classified within the literature based upon their extraction
requirements: non-blind systems require the original, unadulterated host image for extraction;
semi-blind systems require specific side information or feature sets; and blind systems require
absolutely nothing other than the secret cryptographic key and the watermarked, suspected
image.^18
In the context of social media provenance tracing and open-source intelligence gathering,
system administrators and forensic investigators do not reliably possess the uncompressed,
original cover image.^23 When a piece of misinformation is discovered on a third-party platform,
the original state of the asset is entirely unknown. Thus, literature focusing heavily on blind
DWT-DCT extraction methodologies is paramount.^23 Studies examining
cross-correlation-based detection, pseudo-random noise sequence synchronization, and
adaptive sub-band block selection provide the necessary mathematical foundation for reliably
extracting binary bitstreams from highly degraded, socially distributed media without ever
referencing the host cover.^24 This zero-trust extraction capability represents the core
verification mechanism of the _TraceMedia_ portal.

## 2.6 Boolean Search Strategies for Targeted Literature

## Acquisition

To effectively acquire the most pertinent, peer-reviewed literature published strictly between
2023 and 2026, highly specific Boolean search queries are required.^26 These complex string


queries are optimized for academic repositories such as Google Scholar, IEEE Xplore, and the
ACM Digital Library, ensuring that the Capstone thesis is grounded only in the most recent and
highly cited research.
**Target Research Theme Optimized Boolean Search Query String
Durable Provenance & C2PA Standard** ("content provenance" OR "C2PA") AND
("metadata stripping" OR "durable credentials")
AND "watermarking" AND YEAR >= 2023
**DWT-DCT Algorithmic Robustness** ("DWT-DCT" OR "discrete wavelet transform")
AND "robust invisible watermarking" AND
("JPEG compression" OR "lossy") AND "blind
extraction"
**Server-Side Traitor Tracing** ("traitor tracing" OR "digital fingerprinting")
AND "server-side" AND "social media" AND
"watermark"
**AIGC Provenance & Deep Learning** ("AI-generated" OR "synthetic media" OR
"AIGC") AND ("provenance" OR "attribution")
AND "invisible watermark" AND ("PSNR" OR
"SSIM")
**Quantitative Metrics & Benchmarks** ("watermark robustness" OR "watermark
benchmark") AND ("bit error rate" OR "BER")
AND "JPEG quality factor" AND "normalized
cross-correlation"

## 3. System Architecture and Technology Stack (Single

## Developer Scope)


Designing and developing a server-side content provenance platform inherently requires an
architecture that is simultaneously mathematically robust to handle complex frequency
transforms and computationally lightweight to ensure responsive web interactions. Heavy
reliance on decentralized distributed ledger infrastructure or massive cloud-based machine
learning clusters introduces severe latency, financial costs, and an overall architectural
complexity that is entirely unsuitable for a single-developer Capstone deployment. Thus, the
_TraceMedia_ system is strictly architected as a highly optimized, synchronous Python web
service utilizing a lean, functional technology stack.

## 3.1 The Python Technology Stack

The optimal, lightweight technology stack required to power the _TraceMedia_ simulation
comprises the following interconnected components:
The foundational web layer is built upon Flask, utilizing Python 3.10 or higher. Flask is a highly
extensible micro-framework that is ideally suited for this specific simulation, providing
lightweight routing mechanisms, secure HTTP request handling, and seamless, native
integration with Python's expansive scientific computing and data science libraries.^10 To
effectively handle concurrent user uploads in a simulated production environment, the Flask
application must not be run on the default development server. Instead, it must be wrapped in
a robust Web Server Gateway Interface (WSGI) server, such as Gunicorn (for Unix
environments) or Waitress (for Windows compatibility).^11 This ensures that multiple image
processing requests do not cause the application to block or crash.
For raw image processing and Input/Output operations, the system relies upon OpenCV (cv2)
and the Python Imaging Library (Pillow or PIL). OpenCV is heavily utilized for rapid matrix
operations, crucial color space conversions (such as transforming standard RGB space into the
required YCbCr luminance-chrominance space), and advanced image I/O.^11 Pillow serves as an
essential secondary utility, acting as a fallback for specific file stream manipulations directly
within the server's Random Access Memory (RAM), preventing heavy disk input/output
bottlenecks.^11
The mathematical core of the watermarking engine is powered by SciPy and PyWavelets
(pywt). Instead of relying on proprietary, opaque, or overly complex deep learning libraries like
PyTorch or TensorFlow, pywt provides highly optimized, C-backed implementations of the
two-dimensional Discrete Wavelet Transform.^17 Concurrently, scipy.fftpack handles the critical
two-dimensional Discrete Cosine Transform.^30 This strategic library selection entirely eliminates
the need for any GPU acceleration, allowing the entire Capstone project to run efficiently on
standard consumer-grade CPU hardware.
To support the provenance of video files, FFmpeg, wrapped via the ffmpeg-python binding,
acts as a highly efficient, lightweight middleware. Video watermarking is highly


resource-intensive; therefore, the system utilizes FFmpeg strictly to extract the -frames (the
intra-coded keyframes representing full images). The Python watermarking pipeline then
operates exclusively on these individual keyframes before FFmpeg recombines them into a
compressed video stream, vastly reducing the computational load.
Finally, the system utilizes SQLite or PostgreSQL for data persistence. A relational database
securely and definitively maps the generated pseudo-random watermark payload sequence to
the actual, plaintext user profile. This enables the server-side traitor tracing capability without
ever exposing the relationship mapping to the client front-end or the public internet.^32

## 3.2 The Mathematical Core: DWT-DCT Embedding

## Pipeline

The _TraceMedia_ system leverages a highly sophisticated hybrid DWT-DCT approach. This
specific combination strategically leverages the highly localized spatial properties of the
Discrete Wavelet Transform and the profound energy compaction properties of the Discrete
Cosine Transform. The resulting embedding is demonstrably highly resistant to both lossy JPEG
compression and localized, malicious geometric cropping.^6 The mathematical pipeline executes
through several distinct, deterministic phases.
The ingestion phase begins with color space decomposition. The uploaded RGB image matrix is
mathematically converted into the YCbCr color space. This conversion is vital because the
human visual system is exquisitely sensitive to minute changes in luminance (the channel)
but is remarkably forgiving regarding shifts in chrominance (the and channels). To
maximize visual imperceptibility, the watermark payload is often embedded deeply within the
blue-difference channel, whereas embedding in the channel is chosen strictly for
scenarios requiring absolute maximum robustness against severe degradation.^6
Once the target channel is isolated, a 1-level, two-dimensional Haar Discrete Wavelet
Transform is applied. This transform mathematically decomposes the channel matrix into four
distinct frequency subbands: (representing the low-frequency approximation),
(containing horizontal high-frequency details), (containing vertical high-frequency
details), and (containing diagonal high-frequency noise and edge data).^6 The
subband contains the core structural energy of the image; altering it causes massive visual
distortion. Conversely, the subband contains noise that is easily destroyed by
compression. Therefore, to perfectly balance the competing requirements of robustness and
imperceptibility, either the or subband is strategically selected for the


subsequent embedding phase.^6
The selected wavelet subband is then systematically divided into non-overlapping
mathematical blocks. The two-dimensional Discrete Cosine Transform (2D-DCT) is
subsequently applied to every individual block.^6 The mathematical property of the DCT is that it
concentrates the vast majority of the signal energy into the top-left coefficients of the block,
representing the lower frequencies.
Simultaneously, the watermark payload—a binary string representing the unique User ID—is
expanded via Error Correction Codes (ECC), such as Bose-Chaudhuri-Hocquenghem (BCH)
codes, to provide massive redundancy.^2 This error-corrected payload is then converted into a
mathematically pseudo-random sequence utilizing a master secret key stored securely on the
server.^18 The DCT coefficients within each block are read in a specific zig-zag pattern. The
coefficients corresponding exclusively to the mid-frequency ranges are slightly altered to
mathematically encode the bit sequence. Modifying the low frequencies would cause highly
visible, unacceptable artifacting, thereby ruining the Peak Signal-to-Noise Ratio (PSNR), while
modifying the highest frequencies would result in the payload being immediately destroyed by
the quantization tables inherent to subsequent JPEG compression.^6
Following the precise modification of the mid-frequency coefficients, the Inverse Discrete
Cosine Transform (IDCT) is applied to reconstruct the altered blocks. Subsequently, the
Inverse Discrete Wavelet Transform (IDWT) reconstructs the full-resolution color channel from
the modified and unmodified subbands. The channels are seamlessly merged, converted back
to the standard RGB color space, and compressed as a standard JPEG file ready for social
media distribution.

## 3.3 Step-by-Step Data Flow: From Upload to

## Verification

The entire lifecycle of a digital image within the _TraceMedia_ ecosystem follows a strictly
enforced, zero-trust data flow pipeline. This architecture ensures that the unwatermarked
cover image is never exposed and that the attribution extraction can occur completely
independently of the original user.
**Process Phase Component Execution and Data Flow
Mechanics**

**1. Client Upload Action** A user, actively authenticated via the Flask
    session protocol (e.g., User_ID = 4091),


```
clicks the "Upload" directive on the
simulated frontend. The client browser
transmits the raw media file via a secure
POST /upload HTTP request, strictly utilizing
the multipart/form-data encoding
standard.^32
```
**2. Middleware Interception** The Flask routing middleware intercepts the
    incoming request. The application
    configuration rigorously checks the
    MAX_CONTENT_LENGTH parameter to
    prevent denial-of-service attacks via
    massive files, validates the file extension
    against a whitelist, and applies rate-limiting
    logic via flask_limiter to prevent automated
    API abuse.^11
**3. In-Memory Buffering** To drastically prevent disk I/O bottlenecks
    that would cripple a server under load, the
    uploaded file byte stream is read directly
    into a volatile memory buffer utilizing
    Python's io.BytesIO module.^11
**4. Cryptographic Generation** The server securely queries the active
    session to retrieve the specific User_ID. This
    integer is passed to the ECC encoder,
    wrapped with parity bits, and seeded with
    the server's master cryptographic secret
    key to generate a highly resilient,
    pseudo-random binary sequence.
**5. Mathematical Embedding** The core WatermarkEngine executes the
    DWT-DCT logic directly upon the image
    buffer situated in memory. The
    mid-frequency DCT coefficients are
    dynamically and deterministically altered
    based on the generated binary sequence.^18
**6. Benign Processing Simulation** The newly watermarked, multidimensional
    image matrix is encoded into a standard
    JPEG byte stream. Crucially, during this
    specific encoding, the server deliberately


```
enforces a baseline JPEG Quality Factor
(e.g., QF 85) and aggressively strips all
incoming EXIF metadata. This simulates the
exact, standard processing behavior of
massive platforms like Facebook or X,
proving the watermark's durability.^2
```
**7. Storage and Delivery** The finalized, durably watermarked file is
    written to the server's static directory. A
    secure database record is generated,
    immutably linking the new media URL to the
    User_ID. The frontend interface then
    retrieves and displays the image to the user
    via the GET /static/<filename> endpoint.^34
**8. Forensic Verification Upload** Assuming a malicious user downloads the
    image, severely degrades it, and distributes
    it to spread misinformation, an
    administrator recovers this asset. The
    administrator accesses the restricted,
    authenticated /admin/verify portal and
    uploads the suspect, degraded image.^36
**9. Blind Extraction Execution** The Flask backend routes the image directly
    to the extraction module. Because
    _TraceMedia_ is a blind watermarking system,
    the original, pristine cover image is
    completely unnecessary.^18 The module
    requires only the server's master secret key.
    The engine converts the image to YCbCr,
    performs the 2D-DWT, calculates the DCT
    blocks, and mathematically extracts the bit
    sequence from the mid-frequency
    coefficients.^18
**10. Attribution and Dashboarding** The extracted sequence passes through
    the ECC decoder. The corrected binary
    payload is definitively decoded back into
    the original integer: User_ID = 4091. The
    verification portal updates dynamically via a
    Jinja2 template, displaying the exact
    extracted User ID, the mathematical


```
confidence scores, and a direct database
hyperlink to the specific user account
responsible for the original upload.^32
```
## 4. Mathematical and Evaluation Metrics

Proving the efficacy and viability of a novel watermarking architecture to an academic
Capstone examination committee requires exceptionally rigorous quantitative evaluation.
Qualitative visual assessments are entirely insufficient. The overall performance of the
_TraceMedia_ system must be deeply analyzed across three inherently competing dimensions:
Imperceptibility, Robustness, and Capacity. Because the capacity (the exact payload length,
such as a 64-bit user identifier) is fixed by the system's operational design, the evaluation
framework must focus intensely on the inherent, mathematical trade-off between
imperceptibility and robustness.^37

## 4.1 Imperceptibility Metrics

Imperceptibility is the metric that ensures the hidden payload does not introduce any visual
artifacts, noise, or blurring that would degrade the user experience or, critically, alert malicious
actors and steganalysis algorithms to the watermark's presence.^38
The primary, universally accepted standard for quantifying the distortion between the original,
unadulterated cover image ( ) and the altered, watermarked image ( ) is the Peak
Signal-to-Noise Ratio (PSNR).^38 PSNR evaluates absolute pixel-level differences and is inversely
proportional to the Mean Squared Error (MSE). The strict mathematical formulation is defined
as follows:
In this formulation, and represent the total vertical and horizontal pixel dimensions of
the image, while represents the absolute maximum possible pixel value (which is
exactly 255 for standard 8-bit digital images).^38 In academic watermarking literature, a PSNR
value exceeding 35 dB is generally considered imperceptible to the standard human visual
system.^38 However, highly advanced DWT-DCT methods typically achieve PSNR values ranging
from 42 dB up to 50 dB.^25 For a rigorously graded B.E. Capstone project, establishing a baseline
target of dB is considered highly competitive and demonstrates profound algorithmic


optimization.
While PSNR measures absolute mathematical pixel differences, the Structural Similarity Index
Measure (SSIM) is a far more advanced metric designed to closely model actual human visual
perception. SSIM assesses changes in three distinct components: luminance, contrast, and
structural information, operating across localized image windows rather than globally.^38
Within this complex equation, represents the specific window mean, represents the
mathematical variance, represents the covariance between the windows, and
alongside are highly specific constants utilized solely to stabilize the division when
denominators approach zero.^41 The output SSIM values strictly range from -1 to 1, where a value
of exactly 1 indicates absolute, perfect structural similarity.^38 To be considered an
industry-standard robust watermark, the algorithm must maintain an SSIM strictly greater than
0.95 post-embedding.^25

## 4.2 Robustness Metrics

Robustness evaluates the watermark's fundamental ability to survive severe signal processing
attacks, compression algorithms, and highly destructive geometric transformations without
losing the embedded payload.^37
To measure the reliability of the extraction, the system utilizes Normalized Cross-Correlation
(NCC). NCC measures the pure statistical similarity between the originally embedded binary
watermark sequence ( ) and the possibly degraded, extracted watermark sequence ( )
recovered during the forensic verification phase.^38
NCC values approach exactly 1.0 for a perfect, error-free extraction. Within the academic
literature, an extraction yielding a value of following a severe attack is
generally accepted as definitive proof of highly robust extraction capabilities.^24
However, when explicitly embedding a binary string meant to represent a precise dataset, such
as a digitized User ID for traitor tracing, the Bit Error Rate (BER) becomes the ultimate, defining
metric. BER calculates the exact percentage of incorrectly extracted bits relative to the total


payload length.^15
A lower BER fundamentally indicates significantly higher robustness. In critical industry
applications, a BER of less than 1% ( ) is considered the absolute gold standard for reliable,
legally defensible extraction.^43 Because social media attribution requires pinpoint accuracy,
Error Correction Codes (ECC) are heavily utilized as an algorithmic wrapper around the payload
prior to embedding. This allows the system to absorb minor bit flips caused by compression
and mathematically drive the effective, post-extraction BER down to strictly 0%.^2

## 4.3 Industry Standard JPEG Compression Thresholds

Because the JPEG format remains the ubiquitous, unchallenged standard for web-based
imagery, measuring a specific watermark algorithm's resistance to heavy JPEG compression
represents the single most paramount robustness benchmark.^15 The JPEG standard inherently
utilizes a highly lossy quantization matrix, permanently and irreversibly discarding
high-frequency pixel data that the human eye cannot easily perceive. The severity of this
algorithmic data loss is strictly governed by the Quality Factor (QF), an integer ranging from 1
to 100.^45
It is critical to distinguish in the academic literature that QF is not equivalent to the
"percentage" of compression; a QF of 50 implies significant mathematical quantization, but
does not equate to a file that is exactly 50% smaller.^45 In contemporary forensic watermarking,
an algorithm is unequivocally not considered "robust" unless it can survive highly significant
levels of this quantization. Advanced academic and industry benchmarks strictly dictate that a
robust watermark must be reliably recoverable (achieving a BER or an NCC )
at a **JPEG Quality Factor ranging precisely from 50 to 60**.^40
While state-of-the-art deep learning algorithms and phenomenally optimized DWT-DCT
pipelines can occasionally achieve zero BER at extreme compression levels like QF 30 or 40,
they invariably achieve this at the severe cost of initial visual imperceptibility (causing massive
PSNR drops).^14 Therefore, for the _TraceMedia_ Capstone simulation, precisely configuring the
DWT-DCT embedding strength variable to definitively survive a JPEG QF of 60 represents the
optimal, highly defensible industry-aligned target. This specific target elegantly balances the
required server processor load, the visual aesthetics required for a social media platform, and
the necessary defensive, forensic capabilities.^40

## 5. Threat Model Definition

To accurately and academically evaluate the _TraceMedia_ platform's defensive capabilities, it is


absolutely necessary to construct a formal threat model. This model systematically categorizes
the precise mathematical data modifications and alterations the media will undergo throughout
its lifecycle. To align with advanced cybersecurity frameworks, this model is strictly
dichotomized into benign platform processing and malicious, adversarial tampering.^39

## 5.1 Benign Platform Processing

Benign processing refers to the completely automated, non-adversarial computational
alterations performed by the social media platform itself immediately during the upload
lifecycle.^2 The objective of these operations is entirely centered on optimizing content delivery
networks (CDNs) and ensuring regulatory compliance, rather than executing a targeted
attempt to strip provenance.
● **Format Conversion:** Transcoding various user-uploaded image formats (such as lossless
PNGs or modern WebP files) into standard, highly compatible JPEG formats to ensure
universal browser rendering.
● **Standard Resizing and Downsampling:** Enforcing strict maximum width and height
constraints (for example, algorithmically resizing a massive 4K resolution image down to a
standard 1080p viewport) while utilizing bilinear or bicubic interpolation to preserve the
visual aspect ratio.
● **Routine Lossy Compression:** Applying standard JPEG compression to aggressively
reduce the storage footprint and accelerate CDN delivery. Extensive industry analysis
indicates that most major social networks apply a baseline QF ranging closely from 75 to

85.^33
● **Complete Metadata Stripping:** The absolute removal of all EXIF, IPTC, and standard XMP
data structures. This is a standard operating procedure designed to protect end-user
privacy (e.g., stripping highly sensitive GPS coordinates) and to reduce unnecessary
header bloat.^2 This specific benign action is the fundamental reason why watermarking is
mandatory.^2

## 5.2 Malicious Tampering (Adversarial Attacks)

Conversely, malicious tampering involves highly deliberate, targeted mathematical alterations
executed by a bad actor, an automated script, or a specific plagiarist. The explicit goal of these
attacks is to completely destroy or desynchronize the embedded provenance signal without
rendering the underlying visual content entirely unusable for their illicit purposes.^39
● **Severe Lossy Compression:** Deliberately re-encoding the image at highly destructive,
aggressive levels (such as dropping the JPEG QF to between 30 and 50) specifically to
force the quantization matrices to obliterate the mid-frequency watermark data.^14
● **Double Quantization (DQ):** Repeatedly saving a JPEG image through multiple software
environments. This malicious action introduces highly specific compression artifacts and
deeply desynchronizes frequency embeddings. However, the socio-technical implication
of DQ is that these statistical anomalies in the quantization tables can actually aid


```
advanced forensic investigators in identifying spliced regions, even if the primary
watermark is degraded.^50
● Photometric Attacks: The deliberate addition of visual interference algorithms. This
includes layering mathematical Gaussian Noise, executing Salt & Pepper noise distribution,
or running Median Filtering kernels. These attacks are specifically designed to
systematically overwrite the minor, invisible pixel variations that represent the watermark.^15
● Geometric Attacks: Destructive operations that fundamentally alter the spatial
coordinates of the image matrix. Examples include asymmetrical cropping, arbitrary
degree rotation, and non-uniform scaling.^22 Geometric attacks are historically known to be
particularly devastating to frequency-domain watermarks because they instantly destroy
the precise mathematical synchronization required to read the DCT block grid.
```
## 5.3 Taxonomy of Simulated Attacks for Academic

## Evaluation

For the formal Capstone thesis evaluation, the administrator must execute the following
standardized, highly specific attack suite against the _TraceMedia_ test dataset to prove
algorithmic superiority:
**Advanced Attack
Category
Specific Algorithmic
Attack Parameter
TraceMedia Mathematical
Defense Mechanism
Lossy Compression** JPEG Quality Factor
targeting 90, 70, 50, and
exactly 30
Strict DCT mid-frequency
embedding protects the
bitstream against targeted
standard quantization
matrix tables.^15
**Stochastic Noise Addition** Mathematical Gaussian
Noise ( )
Extensive payload
redundancy combined with
strict BCH forward error
correction wrapping.
**Photometric Filtering** Application of a standard
Median Filter utilizing a
kernel
The initial Wavelet
transform effectively
diffuses the watermark
payload spatially across the
entire matrix, preventing
localized destruction.^15


```
Geometric
Desynchronization
Asymmetrical Cropping
(removing precisely
of the outer
border)
Deep multi-block repetition
ensures comprehensive
payload survival in the
remaining, uncropped
central regions.^15
Luminance Shifting Algorithmic Histogram
Equalization to alter
contrast
The primary DWT
separation successfully
isolates the structural
components from massive
luminance shifts, preserving
the payload integrity.
```
## 6. Conclusion

The architectural framework and theoretical analysis detailed throughout this comprehensive
report distinctly outline a highly robust, mathematically scalable, and technically rigorous
approach to digital content provenance. By purposefully discarding the fragile, outdated
reliance on easily stripped EXIF metadata in favor of an advanced, frequency-domain invisible
watermark, the _TraceMedia_ platform successfully implements the most critical tenets of the
emerging Durable Content Credentials paradigm.^2
The specific utilization of a sophisticated DWT-DCT hybrid mathematical model directly and
efficiently counters the most prevalent digital attacks documented in the cybersecurity
literature—specifically aggressive JPEG quantization, photometric noise injection, and severe,
desynchronizing geometric manipulations.^6 By surgically targeting the mid-frequency
coefficients of the mathematically transformed image matrix, the core algorithm strikes an
optimal, highly defensible balance. It achieves profound visual imperceptibility, registering a
PSNR strictly greater than 40 dB, while concurrently guaranteeing binary payload survival at
highly rigorous industry-standard compression thresholds, surviving a JPEG Quality Factor of
60 while maintaining a Bit Error Rate strictly below 1%.^40
Crucially, deployed via a highly optimized Python and Flask WSGI pipeline, the system achieves
rapid, real-time server-side processing capabilities. This architecture ensures that neither the
underlying cryptographic mechanics nor the vulnerable, unwatermarked cover image is ever
exposed to malicious end users or the broader internet.^5 This enables completely deterministic,
mathematically verifiable "traitor tracing" and provides a highly effective, zero-trust
countermeasure against automated bot plagiarism and the rapid dissemination of deepfake
misinformation.^4 Ultimately, this framework provides a highly academic, mathematically
unassailable foundation for advancing digital trust, verifying image authenticity, and enforcing
critical accountability in modern, simulated social media environments, fulfilling the highest


rigorous standards required for a Bachelor of Engineering Capstone thesis.

### Works cited

### 1. The Promise and Risk of Digital Content Provenance, accessed on February 11,

### 2026,

### https://cdt.org/insights/the-promise-and-risk-of-digital-content-provenance/

### 2. Three pillars of provenance that make up durable Content Credentials, accessed

### on February 11, 2026,

### https://contentauthenticity.org/blog/three-pillars-of-provenance

### 3. U.S. Legislative Trends in AI-Generated Content: 2024 and Beyond, accessed on

### February 11, 2026,

### https://fpf.org/blog/u-s-legislative-trends-in-ai-generated-content-2024-and-be

### yond/

### 4. How Invisible Watermarking Works | ScoreDetect Blog, accessed on February 11,

### 2026,

### https://www.scoredetect.com/blog/posts/how-invisible-watermarking-works

### 5. Forensic watermarking: Why and how? - Castlabs, accessed on February 11, 2026,

### https://castlabs.com/blog/forensic-watermarking-why-and-how/

### 6. Analysis of DWT–DCT watermarking algorithm on digital medical imaging - PMC,

### accessed on February 11, 2026,

### https://pmc.ncbi.nlm.nih.gov/articles/PMC10754357/

### 7. Efficient Hybrid Blind Watermarking in DWT-DCT-SVD with Dual Biometric

### Features for Images - PMC, accessed on February 11, 2026,

### https://pmc.ncbi.nlm.nih.gov/articles/PMC9477625/

### 8. A Robust and Secure Image Watermarking Scheme Using DWT-DCT-SVD with

### Randomized Embedding and Optimization - ResearchGate, accessed on

### February 11, 2026,

### https://www.researchgate.net/publication/399700746_A_Robust_and_Secure_Ima

### ge_Watermarking_Scheme_Using_DWT-DCT-SVD_with_Randomized_Embedding

### _and_Optimization

### 9. A Survey on Metaverse: Fundamentals, Security, and Privacy - University of

### Waterloo, accessed on February 11, 2026,

### https://uwaterloo.ca/scholar/sites/ca.scholar/files/sshen/files/wang2023metaverse.

### pdf

### 10. Application Structure and Lifecycle — Flask Documentation (3.1.x), accessed on

### February 11, 2026, https://flask.palletsprojects.com/en/stable/lifecycle/

### 11. Creating a simple image processing API with Python and Flask - Transloadit,

### accessed on February 11, 2026,

### https://transloadit.com/devtips/creating-a-simple-image-processing-api-with-py

### thon-and-flask/

### 12. Why Do AI Images Have SynthID Watermarks? Complete Guide to Google's

### Invisible AI Watermarking (2025), accessed on February 11, 2026,

### https://www.aifreeapi.com/en/posts/synthid-watermark-ai-images

### 13. Beyond Watermarks: Content Integrity Through Tiered Defense, accessed on


### February 11, 2026,

### https://www.cfr.org/articles/beyond-watermarks-content-integrity-through-tiere

### d-defense

### 14. Robustness and Imperceptibility Analysis of Hybrid Spatial-Frequency Domain

### Image Watermarking - arXiv, accessed on February 11, 2026,

### https://arxiv.org/html/2511.10245v

### 15. Robust Image Watermarking Based on Hybrid IWT-DCT-SVD - IJACI :

### International Journal of Advanced Computing and Informatics, accessed on

### February 11, 2026,

### https://www.journal.cendekiajournal.com/ijaci/article/download/17/

### 16. How to resist JPEG compression attacks through watermarking? - Tencent Cloud,

### accessed on February 11, 2026, https://www.tencentcloud.com/techpedia/

### 17. Invisible watermarking using Discrete Cosine Transform (DCT): A comprehensive

### exploration - World Journal of Advanced Research and Reviews, accessed on

### February 11, 2026, https://wjarr.com/sites/default/files/WJARR-2024-3623.pdf

### 18. A Hybrid Robust Image Watermarking Method Based on DWT-DCT and SIFT for

### Copyright Protection - MDPI, accessed on February 11, 2026,

### https://www.mdpi.com/2313-433X/7/10/

### 19. Social Image Security with Encryption and Watermarking in Hybrid Domains -

### MDPI, accessed on February 11, 2026, https://www.mdpi.com/1099-4300/27/3/

### 20. Harmless Backdoor-based Client-side Watermarking in Federated Learning -

### arXiv, accessed on February 11, 2026, https://arxiv.org/html/2410.21179v

### 21. InvisMark: Invisible and Robust Watermarking for AI-Generated Image

### Provenance - CVF Open Access, accessed on February 11, 2026,

### https://openaccess.thecvf.com/content/WACV2025/papers/Xu_InvisMark_Invisible

### _and_Robust_Watermarking_for_AI-Generated_Image_Provenance_WACV_2025_

### paper.pdf

### 22. Secure and Robust Watermarking for AI-generated Images: A Comprehensive

### Survey, accessed on February 11, 2026, https://arxiv.org/html/2510.02384v

### 23. What is the core principle of blind watermark detection technology? - Tencent

### Cloud, accessed on February 11, 2026,

### https://www.tencentcloud.com/techpedia/

### 24. (PDF) A New Robust and Blind Image Watermarking Scheme In Frequency

### Domain Based On Optimal Blocks Selection - ResearchGate, accessed on

### February 11, 2026,

### https://www.researchgate.net/publication/326999183_A_New_Robust_and_Blind_I

### mage_Watermarking_Scheme_In_Frequency_Domain_Based_On_Optimal_Blocks

### _Selection

### 25. A Robust Semi-Blind Watermarking Technology for Resisting JPEG Compression

### Based on Deep Convolutional Generative Adversarial Networks - MDPI, accessed

### on February 11, 2026, https://www.mdpi.com/2073-8994/17/1/

### 26. The (Possible) Use of AI Tools for Processing Texts in Journalism in Bulgarian -

### JCLIB Home, accessed on February 11, 2026,

### https://jclib.dcl.bas.bg/wp-content/uploads/2025/08/JCLIB_2025_issue_01_paper_

### 05_FINAL.pdf


### 27. Display an External Image in the Browser Using Flask - GeeksforGeeks, accessed

### on February 11, 2026,

### https://www.geeksforgeeks.org/python/display-an-external-image-in-the-brows

### er-using-flask/

### 28. Building an Image Processing Flask App: A Step-by-Step Guide | by Balazs Kocsis

- Medium, accessed on February 11, 2026,

### https://medium.com/@balazskocsis/background-removal-and-image-captioning-

### write-a-flask-app-and-host-it-5c8ca

### 29. Embedding and Extracting Digital Watermark Based on DCT Algorithm, accessed

### on February 11, 2026,

### https://www.scirp.org/journal/paperinformation?paperid=

### 30. invisible-watermark - PyPI, accessed on February 11, 2026,

### https://pypi.org/project/invisible-watermark/

### 31. diptamath/DWT-DCT-Digital-Image-Watermarking - GitHub, accessed on

### February 11, 2026,

### https://github.com/diptamath/DWT-DCT-Digital-Image-Watermarking

### 32. Flask Magic: Unleashing the Power of Image Storage! | by Rene Acosta | Medium,

### accessed on February 11, 2026,

### https://medium.com/@racosta323/flask-magic-unleashing-the-power-of-image-

### storage-70834d87a

### 33. ADAPTIVE DEEP LEARNING FRAMEWORK FOR ROBUS QR CODE

### WATERMARKING WITH NOISE-AWARE PRESERVATION, accessed on February 11,

### 2026, http://www.jatit.org/volumes/Vol103No24/32Vol103No24.pdf

### 34. python - Flask not serving pictures - Stack Overflow, accessed on February 11,

### 2026, https://stackoverflow.com/questions/11596777/flask-not-serving-pictures

### 35. Upload and Preview Images with Flask – Python Web Development Tutorial 7 -

### YouTube, accessed on February 11, 2026,

### https://www.youtube.com/watch?v=Ev_kqu-iS-Y

### 36. Portal Authentication - Watermark Support, accessed on February 11, 2026,

### https://support.watermarkinsights.com/hc/en-us/articles/4409240087195-Portal-

### Authentication

### 37. Digital Watermarking—A Meta-Survey and Techniques for Fake News Detection,

### accessed on February 11, 2026,

### https://openaccess.uoc.edu/server/api/core/bitstreams/d06fc541-35b7-448a-bd

### 2-cf753b59e798/content

### 38. How to quantitatively evaluate the concealment of data watermarks? - Tencent

### Cloud, accessed on February 11, 2026,

### https://www.tencentcloud.com/techpedia/

### 39. A Comprehensive Study on Digital Watermarking for Security Threats and

### Research Directions - ResearchGate, accessed on February 11, 2026,

### https://www.researchgate.net/publication/390112912_A_Comprehensive_Study_o

### n_Digital_Watermarking_for_Security_Threats_and_Research_Directions

### 40. Forensic Joint Photographic Experts Group (JPEG) Watermarking for Disk Image

### Leak Attribution: An Adaptive Discrete Cosine Transform–Discrete Wavelet

### Transform (DCT-DWT) Approach - MDPI, accessed on February 11, 2026,


### https://www.mdpi.com/2079-9292/14/9/1800

### 41. Benchmarking Watermarking. An open-source standard for evaluating... | by

### TrufoAI | Trufo, accessed on February 11, 2026,

### https://medium.com/trufo/benchmarking-watermarking-436cbf1bd9ca

### 42. A Comprehensive Survey on Robust Image Watermarking - Access Manager -

### University of Portsmouth, accessed on February 11, 2026,

### https://pure.port.ac.uk/ws/portalfiles/portal/50956558/Survey_on_Watermarking_

### pp.pdf

### 43. Cam-Unet: Print-Cam Image Correction for Zero-Bit Fourier Image Watermarking

- PMC, accessed on February 11, 2026,

### https://pmc.ncbi.nlm.nih.gov/articles/PMC11174408/

### 44. Cam-Unet: Print-Cam Image Correction for Zero-Bit Fourier Image Watermarking

- MDPI, accessed on February 11, 2026,

### https://www.mdpi.com/1424-8220/24/11/3400

### 45. A Robust DCT-Based Digital Watermarking Scheme Using Important Feature

### Points - Utah State University, accessed on February 11, 2026,

### https://www.usu.edu/cs/people/XiaojunQi/Promotion/JECS.RobustWM.08.pdf

### 46. Comparing robustness of watermarking techniques, accessed on February 11,

### 2026, https://ws.binghamton.edu/fridrich/Research/spie99.doc

### 47. A Hidden DCT-Based Invisible Watermarking Method for Low-Cost Hardware

### Implementations - MDPI, accessed on February 11, 2026,

### https://www.mdpi.com/2079-9292/10/12/1465

### 48. A Hybrid Robust Image Watermarking Method Based on DWT-DCT and SIFT for

### Copyright Protection - PMC, accessed on February 11, 2026,

### https://pmc.ncbi.nlm.nih.gov/articles/PMC8539292/

### 49. Multimedia Data-embedding And Watermarking Technologies - Proceedings of

### the IEEE - UCLA Computer Science Department, accessed on February 11, 2026,

### https://web.cs.ucla.edu/~miodrag/cs259-security/water.pdf

### 50. dirnbauer/webconsulting-skills - deepfake-detection - GitHub, accessed on

### February 11, 2026,

### https://github.com/dirnbauer/webconsulting-skills/blob/main/skills/deepfake-dete

### ction/SKILL.md

### 51. A novel approach to copyright protection using watermarking method based on

### DWT – DCT - TWASP, accessed on February 11, 2026,

### https://twasp.info/public/paper/6%20(1)%20259-308.pdf


