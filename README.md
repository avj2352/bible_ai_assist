# Bible AI Assistant 📖

A proof-of-concept (POC) application designed to help with Bible research using AI-enabled features. Built with Streamlit for an interactive web interface.

## Overview

This application provides an AI-powered chat interface for Bible study and research. It features a modern, theme-switchable UI with a conversational interface for users to ask questions and receive AI-generated responses.

## Project Structure


## Components

### 1. UI Layer (`main.py`)

The main user interface built with Streamlit, featuring:

- **Theme Toggle**: Dark/Light mode switcher with custom styling
  - Dark theme: Dark background (#0e1117) with light text
  - Light theme: White background with dark text
  - Animated theme toggle button positioned in the top-right corner

- **Chat Interface**: 
  - Persistent chat history stored in session state
  - Message display for both user and assistant responses
  - Chat input for user questions
  - Loading spinner during response generation

- **Custom Styling**:
  - Dynamic color scheme based on selected theme
  - Styled chat message containers
  - Smooth transitions and hover effects on UI elements

### 2. Agent Layer (`agent.py`)

Contains the AI agent logic:

- **IMessage Protocol**: Defines the message structure with `role` and `content` fields
  - `role`: Either "user" or "assistant"
  - `content`: The message text

- **get_agent_response()**: Main function for generating AI responses
  - Currently returns a test response (placeholder for actual AI implementation)
  - Takes message history as input
  - Returns structured message object

## Dependencies

- **streamlit** (>=1.54.0): Web application framework
- **httpx** (>=0.28.1): HTTP client library
- **python-dotenv** (>=1.2.1): Environment variable management
- **strands-agents** (>=1.24.0): AI agent framework
- **strands-agents-tools** (>=0.2.19): Tools for agent functionality

## Requirements

- Python >= 3.14

## Installation


## Usage

Run the Streamlit application:


The application will open in your default web browser, where you can:
1. Toggle between dark and light themes using the button in the top-right
2. Enter questions about the Bible in the chat input
3. View AI-generated responses in the chat interface

## Current Status

This is a proof-of-concept implementation. The agent currently returns placeholder responses. Future development will integrate actual AI models for Bible research and analysis.

## Features

✅ Interactive chat interface  
✅ Dark/Light theme toggle  
✅ Persistent chat history  
✅ Responsive UI with custom styling  
🔄 AI integration (placeholder - to be implemented)  

## Future Enhancements

- Integrate actual AI model for Bible Q&A
- Add Bible verse lookup and cross-references
- Implement contextual Bible study features
- Add support for multiple Bible translations
- Include historical and theological context
- Export chat history functionality

## License

Not specified

## Contributing

This is a POC project. Contribution guidelines to be established.
