#include "include/httplib.h"
#include "include/json.hpp"
#include <iostream>
#include <string>

// JSON library ko aasaan naam de diya
using json = nlohmann::json;

int main() {
    httplib::Server svr;

    std::cout << "⏳ C++ Edge Gateway start ho raha hai..." << std::endl;

    // Jab koi Python script se attack bhejega, toh yeh chalega
    svr.Post("/api/v1/analyze", [](const httplib::Request& req, httplib::Response& res) {
        try {
            // 1. Python script ka JSON data read karo
            auto body = json::parse(req.body);
            
            // Default empty string agar body mein 'body' key na ho
            std::string payload_text = body.value("body", ""); 
            
            // 2. Feature Extraction (Sirf microseconds mein ho jayega!)
            int payload_length = payload_text.length();
            int headers_count = req.headers.size();
            
            // 3. AI TFLite Model yahan aayega (Abhi ke liye hum simple string match use kar rahe hain speed test ke liye)
            // Agar payload mein "1=1" hai, toh usko attack maan lo
            bool is_attack = (payload_text.find("1=1") != std::string::npos);
            
            json response_json;
            if (is_attack) {
                res.status = 403; // Attack Blocked!
                response_json["risk_level"] = "Critical";
                response_json["message"] = "Blocked by Ultra-Fast C++ Gateway!";
            } else {
                res.status = 200; // Safe
                response_json["risk_level"] = "Normal";
                response_json["message"] = "Safe Request";
            }
            
            // 4. Result wapas bhejo
            res.set_content(response_json.dump(), "application/json");
            
        } catch(...) {
            // Agar JSON galat format mein aaya toh error do
            res.status = 400;
            res.set_content("Invalid Data", "text/plain");
        }
    });

    std::cout << "🚀 BOOM! Tera C++ Gateway Port 8080 pe chal raha hai!" << std::endl;
    
    // Server ko port 8080 pe on kar do
    svr.listen("0.0.0.0", 8080);
}