# IP Freely — Python Network Scanner

A lightweight Python tool that scans a CIDR network range (e.g., `192.168.1.0/24`) and reports which hosts respond to ICMP ping requests. This script calculates the valid host range, iterates through each address, and displays whether each IP is **UP**, **DOWN**, or returns an **ERROR**.

---

## 📌 Features

- Accepts a CIDR notation input (e.g., `10.0.0.0/24`)
- Converts the CIDR into a usable host range
- Iterates through every valid host in the subnet
- Sends a single ICMP ping to each address
- Reports:
  - Host status (`UP`, `DOWN`, or `ERROR`)
  - Response time (for UP hosts)
- Provides a summary of active, inactive, and error hosts

---

## 🧠 How It Works

### 1. **CIDR Parsing**
The script splits the input into:
- Base IP address  
- Subnet prefix length  

It then calculates:
- Network address  
- Broadcast address  
- Valid host range (network + 1 → broadcast − 1)

### 2. **Host Enumeration**
Every usable IP address in the subnet is generated and stored in a list.

### 3. **Ping Testing**
Each host is pinged once using:

(Windows support can be added by adjusting flags.)

### 4. **Reporting**
For each host, the script prints:


A final summary is displayed at the end.

---

## 🚀 Usage

### **Run the script:**

```bash
python3 ip_freely.py <CIDR>
python3 ip_freely.py 192.168.1.0/24
ip_freely.py     # Main script
README.md        # Documentation

