# Flow Rule Timeout Manager (SDN Project)

## 📌 Overview

This project implements a Software Defined Networking (SDN) controller using POX in a Mininet environment.

It demonstrates:

* Flow rule installation
* Idle timeout handling
* Hard timeout handling
* Flow removal logging
* Traffic blocking using controller logic

---

## 🌐 Network Topology

Single switch topology:

* 1 Switch (s1)
* 3 Hosts (h1, h2, h3)

---

## ⚙️ Technologies Used

* Mininet
* POX Controller
* OpenFlow Protocol
* Ubuntu (Virtual Machine)

---

## 🚀 Features

* Dynamic flow installation
* Idle timeout = 10 seconds
* Hard timeout = 30 seconds
* Blocking traffic from host h2
* Flow expiration logs

---

## ▶️ How to Run

### Step 1: Start Controller

cd ~/pox
python3 pox.py misc.flow_timeout_manager

### Step 2: Start Mininet

sudo mn --topo single,3 --controller=remote,ip=127.0.0.1,port=6633

---

## 🧪 Test Cases

### ✅ Allowed Traffic

h1 ping h3

### ❌ Blocked Traffic

h2 ping h1

### ⏳ Timeout Test

Run ping → stop → wait 10 seconds → flow expires

---

## 📊 Expected Output

* Flow installed logs
* Flow expired logs
* Blocked traffic logs

---

## 🎯 Conclusion

This project demonstrates how SDN controllers dynamically manage network behavior using flow rules.

---

## 👨‍💻 Author

Arnav Choudhary
