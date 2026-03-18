package com.example.chatbot;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

@Service
public class StatusService {

    @Autowired
    private RequestStatusRepository repository;

    public String getStatus(String requestId) {
        return repository.findByRequestId(requestId)
                .map(RequestStatus::getStatus)
                .orElse("Request not found");
    }
}