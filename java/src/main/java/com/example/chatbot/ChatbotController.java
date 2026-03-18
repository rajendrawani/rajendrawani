package com.example.chatbot;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Optional;

@RestController
@RequestMapping("/api")
public class ChatbotController {

    @Autowired
    private StatusService statusService;

    @Autowired
    private EmployeeService employeeService;

    @GetMapping("/status/{requestId}")
    public ResponseEntity<String> getStatus(@PathVariable String requestId) {
        String status = statusService.getStatus(requestId);
        return ResponseEntity.ok(status);
    }

    @GetMapping("/employee/{id}")
    public ResponseEntity<Employee> getEmployee(@PathVariable Long id) {
        Optional<Employee> employee = employeeService.getEmployeeById(id);
        if (employee.isPresent()) {
            return ResponseEntity.ok(employee.get());
        } else {
            return ResponseEntity.notFound().build();
        }
    }
}