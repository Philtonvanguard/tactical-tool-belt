# Chapter 34: IT, CompTIA, Computer Rig

## Computer Hardware and IT Fundamentals: A Deep Dive

## Computer Components and Systems

## Motherboard

- Central circuit board that connects all components
- Contains CPU socket, RAM slots, expansion slots (PCIe), and various connectors
- Form factors include ATX, micro-ATX, mini-ITX determining physical size and layout
- BIOS/UEFI firmware manages hardware initialization and boot processes
- Chipset determines compatible components and available features

## CPU (Central Processing Unit)

- The "brain" of the computer that executes instructions
- Key specifications: cores, threads, clock speed (GHz), cache size
- Socket types (AM4/AM5 for AMD, LGA1700 for newer Intel) must match motherboard
- Thermal design power (TDP) indicates heat generation and cooling requirements
- Architectures include x86-64 (AMD/Intel) and ARM (mobile devices, newer Macs)

## RAM (Random Access Memory)

- Temporary high-speed storage for active data and programs
- DDR4/DDR5 are current standards with different speeds and power requirements
- Measured in GB with common configurations from 8GB to 64GB
- Specifications include capacity, speed (MHz), timings (CL values), and voltage
- Dual/quad-channel configurations improve performance through parallel data access

## Storage Devices

- Hard Disk Drives (HDDs)
    - Mechanical storage using magnetic platters
    - Higher capacity per dollar but slower access times
    - 7200 RPM drives offer better performance than 5400 RPM
    - Suitable for mass storage and archiving
- Solid State Drives (SSDs)
    - Flash memory-based with no moving parts
    - Much faster read/write speeds than HDDs
    - Interface types: SATA (up to ~550MB/s), NVMe (up to ~7000MB/s)
    - Form factors: 2.5" SATA, M.2, PCIe add-in cards

## Graphics Processing Unit (GPU)

- Specialized processor for rendering images, video, and 3D graphics
- Two main manufacturers: NVIDIA and AMD
- Specifications include VRAM amount, memory bandwidth, CUDA/Stream processors
- Critical for gaming, video editing, 3D rendering, and AI workloads
- Variants include discrete cards and integrated solutions within CPUs

## Power Supply Unit (PSU)

- Converts AC power to DC for computer components
- Wattage rating indicates maximum power delivery capability
- Efficiency ratings (80+ Bronze/Silver/Gold/Platinum/Titanium)
- Modular, semi-modular, or non-modular cable management options
- Protection features include OVP, UVP, OCP, OPP, and SCP

## Cooling Systems

- Air Cooling
    - CPU heatsinks with fans
    - Case fans for airflow (intake and exhaust)
    - Fan sizes typically 80mm, 120mm, 140mm
- Liquid Cooling
    - All-in-one (AIO) closed-loop systems
    - Custom loops with separate pumps, radiators, reservoirs
    - Higher cooling capacity but greater complexity and cost

## CompTIA Certification Tracks

## CompTIA A+

- Entry-level IT certification covering hardware and software troubleshooting
- Two exams: Core 1 (hardware, networking) and Core 2 (software, security)
- Topics include PC components, peripheral devices, mobile devices, networking
- Troubleshooting methodology and basic security principles
- Operating system installation, configuration, and maintenance

## CompTIA Network+

- Intermediate networking certification
- Covers network architecture, operations, security, and troubleshooting
- Topics include network topologies, protocols (TCP/IP), ports, and services
- Network implementation with physical and virtual components
- Network security concepts and implementation

## CompTIA Security+

- Foundational IT security certification
- Focuses on threat identification, risk management, cryptography
- Topics include access control, identity management, security protocols
- Incident response and disaster recovery procedures
- Security architecture principles and implementation

## CompTIA Server+

- Focused on server hardware and software technologies
- Covers server architecture, administration, storage, security, and troubleshooting
- Virtualization technologies and cloud computing concepts
- Disaster recovery and business continuity strategies
- Server maintenance and updates management

## Building a Computer Rig

## Planning and Component Selection

- Determine use case: gaming, productivity, content creation, etc.
- Establish budget constraints and performance requirements
- Ensure compatibility between components (CPU/motherboard, RAM compatibility)
- Consider future upgrade paths and expandability
- Research reviews and benchmarks for component reliability and performance

## Assembly Process

- Preparation and Workspace Setup
    - Anti-static precautions (wrist strap, mat)
    - Organize components and fasteners
    - Gather necessary tools (screwdrivers, cable ties)
- Component Installation Sequence
    - Install CPU into motherboard socket
    - Attach CPU cooler with appropriate thermal compound
    - Insert RAM modules into correct slots
    - Mount motherboard into case with standoffs
    - Install storage drives in appropriate bays
    - Insert GPU and other expansion cards
    - Connect all power and data cables
    - Manage cable routing for airflow and aesthetics
- Post-Build Testing
    - Power-on self test (POST)
    - BIOS/UEFI configuration
    - Operating system installation
    - Driver updates and component validation
    - Stress testing to ensure stability

## Troubleshooting Common Issues

- No power/no POST: Check power connections, clear CMOS, test with minimal components
- System instability: Verify RAM seating, update BIOS, check temperatures
- Performance issues: Update drivers, check for thermal throttling, verify component health
- Boot failures: Check boot device priority, repair boot sectors, test storage devices

## IT Industry Standards and Best Practices

## Data Management

- Regular backups following 3-2-1 rule (3 copies, 2 different media, 1 offsite)
- RAID configurations for data redundancy and/or performance
- Data lifecycle management and retention policies
- Encryption for sensitive data at rest and in transit

## System Maintenance

- Regular software updates and security patches
- Scheduled hardware cleaning to prevent dust accumulation
- Component lifespan monitoring and replacement planning
- Documentation of system configurations and changes

## Security Fundamentals

- Principle of least privilege for access control
- Multi-factor authentication implementation
- Network segmentation and firewalls
- Regular security audits and vulnerability assessments

## Comprehensive Computer Hardware and IT Systems: An In-Depth Analysis

## Computer Architecture and Components

## Motherboard (Expanded)

- Form Factors
    - ATX (12" × 9.6"): Standard full-size with maximum expansion options
    - Micro-ATX (9.6" × 9.6"): Mid-size with moderate expansion
    - Mini-ITX (6.7" × 6.7"): Compact with limited expansion
    - E-ATX (12" × 13"): Extended for high-end workstations/servers
    - XL-ATX (13.5" × 10.3"): Specialized for extreme multi-GPU setups
    - ITX variants: Nano-ITX, Pico-ITX for ultra-small form factors
- Chipsets
    - Intel: H610, B660, H670, Z690, Z790 (consumer); C-series (server)
    - AMD: A520, B550, X570, X670E (consumer); WRX80 (workstation)
    - Features differentiate PCIe lanes, USB ports, SATA connections, overclocking support
- Expansion Slots
    - PCIe 3.0/4.0/5.0 (x1, x4, x8, x16 lane configurations)
    - M.2 slots with various key types (B, M, B+M) for SSDs and WiFi cards
    - Legacy: PCI, AGP (older systems)
- Internal Headers
    - USB 2.0/3.0/3.2/Type-C front panel connections
    - Fan headers (CPU, chassis, AIO pump) with PWM/DC control
    - RGB/ARGB headers (5V/12V) for lighting control
    - Front panel audio, TPM, chassis intrusion
- I/O Panel
    - USB ports (2.0/3.0/3.1/3.2/Type-C)
    - Display outputs (HDMI, DisplayPort, VGA, DVI)
    - Audio jacks with different channel configurations
    - Ethernet ports (1GbE/2.5GbE/10GbE)
    - PS/2 connectors (legacy keyboards/mice)
    - BIOS flashback and clear CMOS buttons
- BIOS/UEFI Features
    - Secure Boot implementation
    - Fan curve customization
    - Memory XMP/DOCP profiles
    - CPU overclocking utilities
    - Boot device priority and security settings
    - Hardware monitoring and diagnostic tools

## CPU (Central Processing Unit) - Detailed

- Architecture Components
    - Cores: Individual processing units within a CPU
    - Threads: Virtual cores for parallel task execution
    - Cache hierarchy: L1 (fastest/smallest), L2, L3 (largest/slower)
    - Instruction sets: x86-64, AVX, SSE, FMA, AES-NI
    - Memory controller: Manages data flow to/from RAM
- Performance Metrics
    - Base clock: Default operating frequency
    - Boost clock: Maximum temporary frequency
    - IPC (Instructions Per Clock): Efficiency measurement
    - Single-thread vs. multi-thread performance
    - Benchmark scores: Cinebench, Geekbench, PassMark
- Manufacturing Technology
    - Process nodes: 14nm, 10nm, 7nm, 5nm, 3nm
    - Die size and transistor count
    - Chiplet vs. monolithic designs
    - Advanced packaging technologies (3D stacking)
- Current Generation Models
    - Intel Core series: i3, i5, i7, i9 (13th/14th gen)
    - Intel Xeon (server/workstation)
    - AMD Ryzen series: R3, R5, R7, R9 (5000/7000 series)
    - AMD Threadripper (HEDT) and EPYC (server)
    - ARM-based: Apple M1/M2/M3, Qualcomm Snapdragon
- Advanced Features
    - Virtualization support (Intel VT-x, AMD-V)
    - Encrypted memory (AMD SME, Intel TME)
    - Hybrid architecture (P-cores/E-cores in Intel Alder Lake+)
    - Specialized instruction acceleration (AI, encryption, media)

## RAM (Random Access Memory) - Expanded

- Memory Technologies
    - DDR4: 2133-5333 MHz, 1.2V
    - DDR5: 4800-8000+ MHz, 1.1V, on-die ECC
    - ECC (Error-Correcting Code) variants for servers/workstations
    - LPDDR5/5X for mobile devices
    - HBM (High Bandwidth Memory) for GPUs and specialized applications
- Physical Characteristics
    - DIMM (Desktop): 288-pin (DDR4), 288-pin (DDR5) with different notch positions
    - SO-DIMM (Laptop): 260-pin (DDR4), 262-pin (DDR5)
    - Height profiles: Standard, Low-Profile (LP), RGB/heatspreader variants
    - Single-sided vs. dual-sided modules
- Memory Parameters
    - Capacity: 4GB to 256GB per stick
    - Frequency/speed (MHz/MT/s)
    - Timings: CL, tRCD, tRP, tRAS (primary timings)
    - Secondary/tertiary timings for advanced tuning
    - Voltage requirements and XMP/DOCP profiles
- Memory Architecture
    - Ranks: Single-rank vs. dual-rank vs. quad-rank
    - Bank groups and banks organization
    - Row-buffer size and management
    - Memory controller interaction and command rate
- Advanced Memory Concepts
    - Memory interleaving for bandwidth optimization
    - Channel configurations (dual, triple, quad, hexa, octa)
    - Memory rank multiplication with buffer chips
    - Sub-timing optimization for performance tuning
    - Gear modes for Infinity Fabric/memory controller synchronization

## Storage Technologies - Comprehensive

- Hard Disk Drives (HDDs)
    - Mechanical Specifications
        - Rotational speeds: 5400, 7200, 10000, 15000 RPM
        - Form factors: 3.5" (desktop), 2.5" (laptop), 1.8" (legacy)
        - Platter density and count
        - Cache size: 64MB to 512MB
    - Interface Types
        - SATA I/II/III (1.5/3/6 Gbps)
        - SAS (6/12 Gbps) for enterprise
        - Legacy: IDE/PATA, SCSI
    - Specialized HDD Types
        - CMR (Conventional Magnetic Recording)
        - SMR (Shingled Magnetic Recording) for higher density
        - HAMR (Heat-Assisted Magnetic Recording) for future capacity
        - Helium-filled for reduced friction and power consumption
    - Reliability Metrics
        - MTBF (Mean Time Between Failures): 750,000+ hours
        - Workload rate: TB per year
        - Load/unload cycles: 300,000+ typical
        - Warranty periods and enterprise vs. consumer ratings
- Solid State Drives (SSDs)
    - Memory Cell Types
        - SLC (Single-Level Cell): 1 bit per cell, highest endurance/speed
        - MLC (Multi-Level Cell): 2 bits per cell, balanced
        - TLC (Triple-Level Cell): 3 bits per cell, mainstream
        - QLC (Quad-Level Cell): 4 bits per cell, highest capacity/lowest endurance
        - PLC (Penta-Level Cell): 5 bits per cell, emerging technology
    - Form Factors
        - 2.5" SATA drives
        - M.2 sizes: 2242, 2260, 2280, 22110 (width/length in mm)
        - U.2/U.3 (enterprise)
        - PCIe add-in cards
        - EDSFF (E1.S, E1.L, E3.S, E3.L) for data centers
    - Interface Technologies
        - SATA III (6 Gbps, ~550 MB/s max)
        - NVMe over PCIe 3.0 (up to ~3500 MB/s)
        - NVMe over PCIe 4.0 (up to ~7500 MB/s)
        - NVMe over PCIe 5.0 (up to ~14,000 MB/s)
    - Controller Types
        - Phison E26/E21/E18
        - Silicon Motion SM2264/SM2267
        - Western Digital/SanDisk proprietary
        - Samsung Phoenix/Elpis
        - Marvell controllers
    - SSD Architecture Components
        - NAND flash chips and arrangements
        - DRAM cache (or DRAMless designs)
        - SLC caching mechanisms (dynamic vs. static)
        - Power loss protection capacitors
        - Firmware features and optimization
- Emerging Storage Technologies
    - Optane/3D XPoint
        - Non-volatile memory with DRAM-like access patterns
        - Higher endurance than NAND
        - Used as cache or specialized storage tier
    - Computational Storage
        - In-storage processing capabilities
        - Reduces data movement between storage and CPU
    - Zoned Namespaces (ZNS)
        - SSD management for sequential workloads
        - Improved endurance and performance
    - Storage-Class Memory (SCM)
        - Persistent memory that bridges DRAM and storage
        - Examples: NVDIMM, Intel Optane DC Persistent Memory

## Graphics Processing Unit (GPU) - In-depth

- GPU Architecture Elements
    - Shader cores (CUDA cores for NVIDIA, Stream Processors for AMD)
    - Compute Units/Streaming Multiprocessors
    - Render Output Units (ROPs)
    - Texture Mapping Units (TMUs)
    - Tensor cores for AI acceleration
    - Ray tracing cores for real-time ray tracing
    - Video encode/decode engines
- Memory Subsystem
    - GDDR6/GDDR6X/HBM2/HBM3 memory types
    - Memory bandwidth (GB/s)
    - Bus width (128-bit to 384-bit+)
    - Cache hierarchy (L1/L2/Infinity Cache)
    - Memory compression technologies
- Power and Cooling
    - TDP (Thermal Design Power) ratings
    - Power connectors: 6-pin, 8-pin, 12VHPWR
    - Power stages and VRM design
    - Cooling solutions: air, blower, AIO liquid, waterblock
    - Fan designs and noise characteristics
- Graphics APIs Support
    - DirectX 12/12 Ultimate
    - Vulkan
    - OpenGL
    - Metal (Apple)
    - Specialized compute APIs: CUDA, ROCm, OpenCL
- Display Technologies
    - Maximum resolution and refresh rate support
    - Multi-monitor configurations
    - HDR standards compliance
    - Variable refresh rate: G-Sync, FreeSync
    - Output types: HDMI 2.1, DisplayPort 1.4/2.1, USB-C
- GPU Computing Capabilities
    - FP32/FP64/FP16/INT8 performance
    - AI acceleration performance
    - Specialized workload optimization
    - Driver support for productivity applications

## Power Supply Unit (PSU) - Comprehensive

- Form Factors
    - ATX (standard)
    - SFX (small form factor)
    - SFX-L (extended SFX)
    - TFX (thin form factor)
    - Flex ATX (ultra-compact servers)
- Rail Design
    - Single-rail vs. multi-rail 12V design
    - 3.3V and 5V rail capabilities
    - Current limits per rail
    - Load distribution optimization
- Efficiency Certification
    - 80+ Standard (80% efficiency)
    - 80+ Bronze (85% efficiency)
    - 80+ Silver (88% efficiency)
    - 80+ Gold (90% efficiency)
    - 80+ Platinum (92% efficiency)
    - 80+ Titanium (94% efficiency)
    - Cybenetics ETA certification (alternative standard)
- Protection Features
    - OVP (Over-Voltage Protection)
    - UVP (Under-Voltage Protection)
    - OCP (Over-Current Protection)
    - OTP (Over-Temperature Protection)
    - SCP (Short-Circuit Protection)
    - OPP (Over-Power Protection)
    - Inrush current protection
- Cable Management Options
    - Non-modular (fixed cables)
    - Semi-modular (fixed motherboard cables, modular peripherals)
    - Fully modular (all cables detachable)
    - Cable types: sleeved, ribbon, custom-length
- Internal Components
    - Capacitor quality (Japanese vs. Chinese)
    - Fan type and bearing (sleeve, ball, fluid dynamic)
    - Transformer design
    - Active PFC (Power Factor Correction)
    - Resonant/LLC converters for higher efficiency
    - DC-DC conversion design
- ATX Standards and Evolution
    - ATX 2.x specifications
    - ATX 3.0 with PCIe 5.0 compatibility
    - 12VHPWR connector support
    - ATX12VO (Intel initiative for 12V-only)

## Cooling Systems - Detailed

- Air Cooling Components
    - CPU Heatsink Design
        - Direct contact heatpipes
        - Tower coolers vs. low-profile
        - Fin density and material (aluminum/copper)
        - Asymmetric designs for RAM clearance
        - Stack configurations (single/dual/triple)
    - Fan Specifications
        - Bearing types: Sleeve, Ball, Fluid Dynamic, Magnetic Levitation
        - Static pressure vs. airflow optimization
        - PWM control (4-pin) vs. DC control (3-pin)
        - Fan sizes: 80mm, 92mm, 120mm, 140mm, 180mm, 200mm
        - Noise levels (dBA) and acoustic tuning
    - Thermal Interface Materials
        - Traditional thermal pastes
        - Liquid metal compounds
        - Thermal pads of varying thicknesses and conductivity
        - Graphite thermal pads (reusable)
        - Phase-change materials
    - Case Airflow Considerations
        - Positive vs. negative pressure
        - Dust filtration systems
        - Intake/exhaust configuration
        - Airflow obstructions and optimization
        - Fan placement and orientation
- Liquid Cooling Technologies
    - All-In-One (AIO) Systems
        - Radiator sizes: 120mm, 240mm, 280mm, 360mm, 420mm
        - Pump designs and placement (CPU block integrated, separate)
        - Coolant types and additives
        - RGB and display integration
        - Fan configuration (push, pull, push-pull)
    - Custom Loop Components
        - Pump types: D5, DDC, others
        - Reservoir designs: cylindrical, rectangular, pump-res combos
        - Radiator thickness and fin density (FPI)
        - Tubing: soft (PVC, EPDM) vs. hard (PMMA, PETG, brass)
        - Fittings: compression, barb, quick-disconnect
        - Flow meters and temperature sensors
    - Advanced Cooling Technologies
        - Monoblocks (CPU+VRM cooling)
        - Distro plates for complex routing
        - RAM and M.2 SSD water blocks
        - Passive radiators and external cooling
        - Chiller integration for sub-ambient cooling
- Extreme Cooling Methods
    - Phase-Change Cooling
        - Compressor-based refrigeration systems
        - Sub-zero temperatures for extreme overclocking
        - Condensation prevention techniques
    - Thermoelectric/Peltier Cooling
        - TEC integration with water cooling
        - Power requirements and efficiency
        - Control systems to prevent condensation
    - LN2 (Liquid Nitrogen) Cooling
        - Specialized containers (pots)
        - Insulation methods
        - Temperature monitoring
        - Used primarily for competitive overclocking

## Case and Chassis Design

- Form Factor Compatibility
    - Full Tower (supports E-ATX, ATX, and smaller)
    - Mid Tower (typically ATX, Micro-ATX)
    - Mini Tower (Micro-ATX, Mini-ITX)
    - Small Form Factor (Mini-ITX primarily)
    - Test benches and open-air frames
    - Specialized server chassis (rackmount, pedestal)
- Material Construction
    - Steel (durability, cost-effective)
    - Aluminum (lightweight, premium feel)
    - Tempered glass panels
    - Plastic components
    - Mixed material approaches
    - Sound-dampening materials
- Internal Layout Design
    - Traditional (PSU at top)
    - Modern (PSU shroud, bottom-mounted)
    - Inverted (motherboard on opposite side)
    - Dual-chamber designs
    - Vertical GPU mounting options
    - Cable management spaces and grommets
- External Features
    - Front I/O panel configuration
    - Drive bay accessibility
    - Filtered ventilation
    - Side panel window designs
    - Handles and mobility features
    - RGB integration and control
- Specialized Cooling Features
    - Radiator mounting positions
    - Fan mount locations and sizes
    - Vertical chimney designs
    - Rotatable motherboard trays
    - Removable fan/radiator brackets
    - Integrated fan hubs and controllers
- Advanced Case Technologies
    - Tool-less installation features
    - Hot-swappable drive bays
    - Noise isolation
    - Modular component designs
    - Dust filtration systems
    - Cable management solutions

## CompTIA Certification Portfolio - Comprehensive Overview

## CompTIA A+ (Core Series)

- Core 1 (220-1101) Topics
    - Mobile Devices (15%)
        - Smartphone configurations, synchronization, connectivity
        - Tablet and laptop hardware components
        - Mobile device accessories and ports
        - BYOD considerations and mobile device management
    - Networking (20%)
        - TCP/IP addressing and configuration
        - Wireless standards (802.11a/b/g/n/ac/ax)
        - SOHO router configuration
        - Network types and devices
        - Network services and protocols
    - Hardware (25%)
        - Motherboards, CPUs, memory installation
        - Storage device selection and installation
        - Peripheral devices and connections
        - BIOS/UEFI configuration
        - Custom computer configurations per use case
    - Virtualization and Cloud Computing (11%)
        - Client-side virtualization
        - Cloud models: SaaS, IaaS, PaaS
        - Cloud computing concepts
        - Cloud storage services
    - Hardware and Network Troubleshooting (29%)
        - Motherboard/CPU/RAM failure symptoms
        - Storage device issue resolution
        - Video/display troubleshooting
        - Mobile device hardware problems
        - Network connectivity issues
        - Structured troubleshooting methodology
- Core 2 (220-1102) Topics
    - Operating Systems (31%)
        - Windows versions comparison
        - Installation methods and upgrades
        - Command-line tools
        - Control Panel utilities
        - Administrative tools
        - Windows networking configuration
    - Security (25%)
        - Physical security methods
        - Logical security concepts
        - Wireless security protocols
        - Data destruction and disposal
        - Malware removal procedures
        - Social engineering attacks
    - Software Troubleshooting (22%)
        - Windows boot issues
        - PC operating system issues
        - Security software problems
        - Malware symptoms and removal
        - Mobile OS and application issues
    - Operational Procedures (22%)
        - Documentation best practices
        - Change management procedures
        - Disaster prevention and recovery
        - Safety procedures and environmental controls
        - Incident response
        - Communication and professionalism

## CompTIA Network+ (N10-008)

- Networking Concepts (23%)
    - OSI and TCP/IP Models
        - Layer functions and protocols
        - Encapsulation and decapsulation
        - Protocol data units
    - Network Topologies and Types
        - Physical topologies: bus, star, ring, mesh, hybrid
        - Logical topologies
        - Network segments and backbones
        - WAN, LAN, MAN, PAN, SCADA
    - Cable Types and Standards
        - Copper: Cat5e, Cat6, Cat6a, Cat7, Cat8
        - Fiber: single-mode, multimode
        - Coaxial
        - Serial connections
        - Plenum vs. non-plenum ratings
    - Ethernet Standards
        - 10/100/1000/10G/40G/100G
        - Full-duplex vs. half-duplex
        - Auto-negotiation
        - CSMA/CD and collision domains
- Infrastructure (18%)
    - Network Devices
        - Switches (unmanaged, managed, L2, L3)
        - Routers and routing protocols
        - Wireless access points and controllers
        - Firewalls (stateful, stateless, NGFW)
        - Proxy servers
        - VPN concentrators
    - Virtualization Technologies
        - Virtual switches and NICs
        - Software-defined networking
        - Network function virtualization
        - Hypervisors and virtual appliances
    - Storage Area Networks
        - iSCSI
        - Fibre Channel
        - FCoE
        - NAS vs. SAN architectures
- Network Operations (17%)
    - High Availability and Disaster Recovery
        - Redundant hardware deployments
        - Load balancing technologies
        - Clustering configurations
        - Network device backup and restore
        - Cold site, warm site, hot site planning
    - Network Monitoring
        - SNMP v2/v3
        - Syslog
        - NetFlow/sFlow
        - Port mirroring and packet capture
        - Baselines and performance metrics
    - Network Optimization
        - QoS implementations
        - Traffic shaping and policing
        - Caching engines
        - Link aggregation
- Network Security (20%)
    - Security Devices
        - Next-generation firewalls
        - UTM appliances
        - IDS/IPS systems
        - Honeypots and honeynets
    - Access Control
        - 802.1X
        - NAC (Network Access Control)
        - MAC filtering
        - Port security
    - Network Attacks
        - DDoS (distributed denial of service)
        - Man-in-the-middle
        - DNS poisoning
        - ARP spoofing
        - VLAN hopping
        - Password attacks
- Network Troubleshooting (22%)
    - Troubleshooting Methodology
        - Identify the problem
        - Establish a theory
        - Test the theory
        - Establish a plan of action
        - Implement the solution
        - Verify functionality
        - Document findings
    - Troubleshooting Tools
        - Protocol analyzers
        - WiFi analyzers
        - Cable testers and certifiers
        - TDR/OTDR
        - Loopback adapters
    - Common Network Issues
        - Physical layer problems
        - Duplicate IP addresses
        - Incorrect VLAN assignment
        - DNS resolution failures
        - DHCP scope exhaustion
        - Routing protocol failures

## CompTIA Security+ (SY0-601)

- Attacks, Threats, and Vulnerabilities (24%)
    - Social Engineering
        - Phishing, spear phishing, whaling
        - Vishing, smishing
        - Impersonation
        - Dumpster diving
        - Shoulder surfing
        - Watering hole attacks
    - Attack Types
        - Malware: virus, worm, Trojan, ransomware, spyware
        - Password attacks: brute force, dictionary, rainbow tables
        - Physical attacks: evil maid, hardware keyloggers
        - Adversarial AI
        - Supply chain attacks
        - Cloud-specific attacks
    - Application Attacks
        - Injection attacks (SQL, LDAP, XSS)
        - Buffer overflows
        - Race conditions
        - Request forgeries
        - API attacks
        - Directory traversal
- Architecture and Design (21%)
    - Enterprise Security Architecture
        - Zero trust model
        - Defense in depth
        - Micro-segmentation
        - Security control frameworks
        - Secure configuration guides
    - Security Controls
        - Physical: mantrap, badges, biometrics
        - Technical: encryption, authentication
        - Administrative: policies, training
    - Secure Network Design
        - Network segmentation
        - VPN technologies
        - Remote access solutions
        - NAT and PAT
        - DNS security mechanisms
        - SDN (Software-Defined Networking)
- Implementation (25%)
    - Identity and Access Management
        - Identity providers
        - Federation and single sign-on
        - OAuth, OpenID Connect, SAML
        - RADIUS, TACACS+, LDAP
        - Multi-factor authentication methods
    - PKI Components
        - Certificate authorities
        - Registration authorities
        - Certificate revocation
        - OCSP and CRL
        - Public and private key usage
    - Host Security
        - Endpoint protection platforms
        - Host-based firewalls
        - Application whitelisting
        - Disk encryption
        - TPM and secure boot
        - EDR (Endpoint Detection and Response)
- Operations and Incident Response (16%)
    - Digital Forensics
        - Order of volatility
        - Data acquisition
        - Chain of custody
        - Legal hold
        - Evidence handling
    - Incident Response Procedures
        - Preparation
        - Identification
        - Containment
        - Eradication
        - Recovery
        - Lessons learned
    - Security Operations
        - SIEM implementation
        - Security orchestration, automation, and response (SOAR)
        - Continuous monitoring
        - Log management
        - Configuration management
- Governance, Risk, and Compliance (14%)
    - Organizational Security
        - Security policies and procedures
        - Risk management processes
        - Business impact analysis
        - Disaster recovery planning
        - Business continuity concepts
    - Regulations and Standards
        - PCI DSS
        - HIPAA
        - GDPR
        - SOX
        - FISMA
        - NIST frameworks
        - ISO 27001/27002

## CompTIA Server+ (SK0-005)

- Server Hardware Installation and Management (18%)
    - Server Form Factors
        - Rackmount (1U, 2U, 4U)
        - Tower
        - Blade
        - Micro/nano servers
    - Server Components
        - CPU types: x86, RISC, multi-core
        - Memory: ECC, registered, load-reduced
        - RAID controllers and HBAs
        - Network interface cards
        - GPU integration for specialized workloads
    - Power and Cooling
        - Redundant power supplies
        - UPS sizing and configuration
        - Power distribution units
        - Hot/cold aisle containment
        - BTU calculation
        - Liquid cooling for high-density racks
- Server Administration (30%)
    - OS Installation and Configuration
        - Windows Server editions and roles
        - Linux server distributions
        - Hypervisors: ESXi, Hyper-V, KVM, Xen
        - Installation methods: PXE, imaging, automated
    - Storage Administration
        - Direct-attached storage
        - Storage area networks
        - Network-attached storage
        - RAID levels and implementation
        - Volume management
        - Storage protocols: iSCSI, Fibre Channel, NFS, SMB
    - Server Management
        - Remote management interfaces
        - IPMI and out-of-band management
        - Server health monitoring
        - Performance optimization
        - Resource allocation
        - Command-line administration
- Security and Disaster Recovery (24%)
    - Server Hardening
        - Patch management
        - Secure boot configuration
        - Role-based access control
        - Host-based firewalls
        - Intrusion detection/prevention
        - Endpoint protection
    - Backup Technologies
        - Full, incremental, differential backups
        - Continuous data protection
        - Snapshot technologies
        - Tape libraries and rotation schemes
        - Backup validation and testing
        - Cloud backup integration
    - High Availability
        - Clustering technologies
        - Load balancing configurations
        - Replication methods
        - Failover systems
        - Geographical dispersion
- Troubleshooting (28%)
    - Hardware Troubleshooting
        - POST codes and beep sequences
        - Memory testing and validation
        - Storage subsystem diagnostics
        - Power supply issues
        - Thermal problems
        - Component failure identification
    - OS and Software Troubleshooting
        - Boot problems
        - Service and application failures
        - Performance bottlenecks
        - Log analysis
        - Dependency issues
        - Registry/configuration troubleshooting
    - Network Troubleshooting
        - Connectivity testing
        - Bandwidth and latency issues
        - DNS and DHCP problems
        - Firewall configuration
        - Protocol analysis
        - Authentication failures

## Other Relevant CompTIA Certifications

- CompTIA Linux+ (XK0-005)
    - Command line usage and shell scripting
    - Linux filesystem hierarchy
    - Package management
    - User and group administration
    - System initialization and services
    - Kernel modules and hardware configuration
- CompTIA Cloud+ (CV0-003)
    - Cloud architecture and design
    - Deployment models (public, private, hybrid)
    - Virtualization technologies
    - Resource management
    - Cloud security
    - Business continuity and disaster recovery
- CompTIA CySA+ (Cybersecurity Analyst) CS0-003
    - Threat and vulnerability management
    - Security architecture
    - Security operations
    - Software and systems security
    - Incident response procedures
    - Compliance considerations
- CompTIA PenTest+ (PT0-002)
    - Planning and scoping penetration tests
    - Information gathering techniques
    - Vulnerability scanning
    - Exploitation methods
    - Reporting and communication
    - Tools and code analysis

## Custom PC Building: In-depth Workflow Requirements Analysis and Planning

- Use Case Profiling
    - Gaming (casual, competitive, streaming)
    - Content creation (video editing, 3D rendering)
    - Development (compilation, virtualization)
    - Office productivity
    - Home theater PC (HTPC)
    - Specialized workloads (AI/ML, scientific computing)
- Performance Requirements
    - Target resolution and frame rates for gaming
    - Render time expectations for creative work
    - Compilation speed for development
    - Multitasking capabilities
    - Storage speed and capacity needs
    - Noise and thermal constraints
- Budget Allocation Strategy
    - Performance-to-price ratio assessment
    - Component prioritization based on workload
    - Future upgrade considerations
    - Price/performance sweet spots
    - New vs. refurbished/used component evaluation
    - Peripheral and accessory budgeting
- Compatibility Research
    - CPU and motherboard socket/chipset matching
    - RAM compatibility (speed, timings, QVL lists)
    - Physical size constraints
    - Power requirements calculation
    - Cooling solution clearance
    - PCIe generation compatibility
    - Storage interface availability

## Component Selection and Procurement

- CPU Selection Criteria
    - Single-thread vs. multi-thread performance balance
    - Core/thread count appropriate for workload
    - Integrated graphics requirements
    - Overclocking potential
    - Platform longevity and upgrade path
    - TDP and cooling requirements
    - Feature set (AVX support, virtualization)
- Motherboard Selection Factors
    - VRM quality for power delivery
    - Expansion slot configuration
    - Memory support (slots, speeds, capacity)
    - Connectivity options (USB, Thunderbolt, networking)
