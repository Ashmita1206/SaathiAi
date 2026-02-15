

    subgraph "API Gateway Layer"
        Gateway[API Gateway]
        Auth[Authentication Service]
    end
    
    subgraph "Processing Layer"
        STT[Speech-to-Text Service]
        TTS[Text-to-Speech Service]
        AI[AI Processing Engine]
        Language[Language Detection]
        Simplifier[Text Simplification]
    end
    
    subgraph "Data Layer"
        Content[Content Service]
        Cache[Redis Cache]
        DB[(PostgreSQL Database)]
    end
    
    subgraph "External Services"
        STT_API[Google/Azure STT API]
        TTS_API[Google/Azure TTS API]
        LLM[OpenAI/Gemini API]
    end
    
    Mobile --> Gateway
    Desktop --> Gateway
    Gateway --> Auth
    Gateway --> STT
    Gateway --> AI
    Gateway --> Content
    
    STT --> STT_API
    STT --> Language
    Language --> AI
    AI --> LLM
    AI --> Simplifier
    AI --> Content
    Simplifier --> TTS
    TTS --> TTS_API
    
    Content --> Cache
    Content --> DB
    Cache --> DB
```

### Architecture Principles

1. **Stateless Services**: All services are stateless to enable horizontal scaling
2. **Caching Strategy**: Aggressive caching at multiple layers to support low-bandwidth scenarios
3. **Graceful Degradation**: System remains functional even when external APIs are unavailable
4. **Mobile-First**: Optimized for mobile devices with limited resources
5. **API-Driven**: All functionality exposed through RESTful APIs

## Components and Interfaces

### 1. Frontend Application

**Technology**: React with Progressive Web App (PWA) capabilities

**Key Features**:
- Large touch targets (minimum 60px height)
- Voice recording with visual feedback
- Minimal text, icon-driven navigation
- Offline support through service workers
- Responsive design for various screen sizes

**Interface Elements**:
```typescript
interface UIComponents {
  voiceButton: VoiceRecordingButton;  // Primary interaction
  textInput: OptionalTextInput;        // Alternative input
  responseDisplay: ResponseCard;       // Shows text and plays audio
  languageToggle: LanguageSelector;    // Hindi/English switch
  helpButton: HelpDialog;              // Context-sensitive help
}
```

**User Flow**:
1. User taps large microphone button
2. Visual indicator shows recording in progress
3. User speaks query in Hindi or English
4. Loading animation displays during processing
5. Response appears as text with automatic audio playback
6. User can replay audio or ask follow-up question

### 2. API Gateway

**Technology**: Node.js with Express or Python FastAPI

**Responsibilities**:
- Request routing and load balancing
- Rate limiting and throttling
- Request/response logging
- Error handling and standardization
- CORS and security headers

**Endpoints**:
```python
POST /api/v1/query/voice      # Submit voice query
POST /api/v1/query/text       # Submit text query
GET  /api/v1/schemes          # List government schemes
GET  /api/v1/schemes/{id}     # Get scheme details
GET  /api/v1/resources        # List educational resources
GET  /api/v1/jobs             # List job opportunities
GET  /api/v1/health           # Health check endpoint
```

### 3. Speech-to-Text Service

**Technology**: Python with integration to Google Cloud Speech-to-Text or Azure Speech Services

**Functionality**:
- Accepts audio in multiple formats (WAV, MP3, OGG)
- Supports Hindi and English language detection
- Handles regional accents and speech variations
- Returns transcribed text with confidence scores

**Interface**:
```python
class STTService:
    def transcribe_audio(
        self,
        audio_data: bytes,
        language_hint: Optional[str] = None
    ) -> TranscriptionResult:
        """
        Convert speech to text.
        
        Args:
            audio_data: Raw audio bytes
            language_hint: Optional language code ('hi-IN' or 'en-IN')
            
        Returns:
            TranscriptionResult with text and confidence score
        """
        pass
    
    def detect_language(self, audio_data: bytes) -> str:
        """Detect if audio is Hindi or English."""
        pass
```

**Configuration**:
- Sample rate: 16kHz (optimized for speech)
- Audio compression: Opus codec for bandwidth efficiency
- Timeout: 30 seconds maximum recording length
- Confidence threshold: 0.7 minimum for acceptance

### 4. Text-to-Speech Service

**Technology**: Python with integration to Google Cloud TTS or Azure Speech Services

**Functionality**:
- Generates natural-sounding speech in Hindi and English
- Supports multiple voice profiles (male/female)
- Optimizes audio quality for low-bandwidth delivery
- Caches frequently used responses

**Interface**:
```python
class TTSService:
    def synthesize_speech(
        self,
        text: str,
        language: str,
        voice_profile: str = "default"
    ) -> AudioResponse:
        """
        Convert text to speech.
        
        Args:
            text: Text to convert
            language: 'hi' or 'en'
            voice_profile: Voice characteristics
            
        Returns:
            AudioResponse with audio data and metadata
        """
        pass
    
    def get_cached_audio(self, text_hash: str) -> Optional[bytes]:
        """Retrieve cached audio if available."""
        pass
```

**Audio Optimization**:
- Format: MP3 at 32kbps for low bandwidth
- Fallback: OGG Opus at 24kbps for even lower bandwidth
- Caching: Store audio for common responses (schemes, FAQs)

### 5. AI Processing Engine

**Technology**: Python with LangChain framework

**Core Responsibilities**:
- Query intent classification
- Context management for multi-turn conversations
- Response generation using LLM
- Text simplification to 5th-grade reading level
- Bilingual response handling

**Architecture**:
```python
class AIEngine:
    def __init__(self):
        self.llm = OpenAI()  # or Gemini
        self.intent_classifier = IntentClassifier()
        self.simplifier = TextSimplifier()
        self.context_manager = ConversationContext()
    
    def process_query(
        self,
        query: str,
        language: str,
        session_id: str
    ) -> ProcessedResponse:
        """
        Process user query and generate response.
        
        Pipeline:
        1. Classify intent (scheme, education, job, general)
        2. Retrieve relevant context from previous turns
        3. Query content database if needed
        4. Generate response using LLM
        5. Simplify language
        6. Translate if needed
        """
        pass
```

**Intent Categories**:
- `scheme_inquiry`: Questions about government schemes
- `eligibility_check`: Questions about scheme eligibility
- `education_resource`: Requests for learning materials
- `job_search`: Job opportunity queries
- `general_info`: General questions about services
- `clarification`: Follow-up questions

**Prompt Engineering**:
```python
SYSTEM_PROMPT = """
You are a helpful assistant for rural and low-literacy users in India.
Your responses must be:
- In simple language (5th grade reading level)
- Short sentences (max 15 words)
- Using common everyday words
- Culturally sensitive and respectful
- In {language} language

When explaining government schemes:
- Start with what benefit the user gets
- Explain who can apply in simple terms
- Describe how to apply in steps
- Avoid bureaucratic jargon
"""
```

### 6. Text Simplification Service

**Technology**: Python with custom simplification rules + LLM assistance

**Simplification Strategies**:
1. **Vocabulary Replacement**: Replace complex words with common alternatives
2. **Sentence Splitting**: Break long sentences into shorter ones
3. **Active Voice**: Convert passive constructions to active
4. **Number Formatting**: Convert numbers to spoken format ("5000" → "five thousand")
5. **Jargon Removal**: Replace technical terms with explanations

**Implementation**:
```python
class TextSimplifier:
    def simplify(self, text: str, language: str) -> str:
        """
        Simplify text to 5th-grade reading level.
        
        Steps:
        1. Tokenize sentences
        2. Replace complex words using vocabulary map
        3. Split sentences longer than 15 words
        4. Convert passive to active voice
        5. Format numbers and dates
        6. Validate readability score
        """
        pass
    
    def get_readability_score(self, text: str) -> float:
        """Calculate Flesch-Kincaid grade level."""
        pass
```

**Vocabulary Maps**:
```python
SIMPLIFICATION_MAP = {
    "en": {
        "eligible": "can apply",
        "beneficiary": "person who gets help",
        "subsidy": "money help from government",
        "documentation": "papers needed",
        "application": "form to fill"
    },
    "hi": {
        "पात्र": "जो आवेदन कर सकते हैं",
        "लाभार्थी": "जिसको मदद मिलेगी",
        "सब्सिडी": "सरकार से पैसे की मदद"
    }
}
```

### 7. Content Service

**Technology**: Python FastAPI with PostgreSQL database

**Data Models**:
```python
class GovernmentScheme:
    id: str
    name_en: str
    name_hi: str
    description_en: str
    description_hi: str
    eligibility_criteria: List[str]
    benefits: List[str]
    application_process: List[str]
    category: str  # health, education, agriculture, etc.
    state: Optional[str]  # None for central schemes
    last_updated: datetime
    
class EducationalResource:
    id: str
    title_en: str
    title_hi: str
    description_en: str
    description_hi: str
    resource_type: str  # course, scholarship, tutorial
    level: str  # primary, secondary, higher
    cost: str  # free, paid, subsidized
    url: str
    
class JobListing:
    id: str
    title_en: str
    title_hi: str
    description_en: str
    description_hi: str
    location: str
    job_type: str  # full-time, part-time, contract
    skills_required: List[str]
    education_required: str
    contact_info: str
```

**API Interface**:
```python
class ContentService:
    def search_schemes(
        self,
        query: str,
        category: Optional[str] = None,
        state: Optional[str] = None
    ) -> List[GovernmentScheme]:
        """Search schemes by keywords and filters."""
        pass
    
    def get_scheme_by_id(self, scheme_id: str) -> GovernmentScheme:
        """Retrieve specific scheme details."""
        pass
    
    def search_resources(
        self,
        query: str,
        level: Optional[str] = None,
        resource_type: Optional[str] = None
    ) -> List[EducationalResource]:
        """Search educational resources."""
        pass
    
    def search_jobs(
        self,
        query: str,
        location: Optional[str] = None,
        job_type: Optional[str] = None
    ) -> List[JobListing]:
        """Search job opportunities."""
        pass
```

### 8. Caching Layer

**Technology**: Redis for in-memory caching

**Caching Strategy**:
- **L1 Cache**: Frequently accessed schemes and FAQs (TTL: 24 hours)
- **L2 Cache**: Audio responses for common queries (TTL: 7 days)
- **L3 Cache**: Search results (TTL: 1 hour)

**Cache Keys**:
```python
# Scheme cache
f"scheme:{scheme_id}:{language}"

# Audio cache
f"audio:{text_hash}:{language}:{voice_profile}"

# Search cache
f"search:schemes:{query_hash}:{filters_hash}"
```

## Data Flow

### Voice Query Flow

```mermaid
sequenceDiagram
    participant User
    participant Frontend
    participant Gateway
    participant STT
    participant AI
    participant Content
    participant TTS
    participant Cache
    
    User->>Frontend: Tap mic button & speak
    Frontend->>Gateway: POST /api/v1/query/voice (audio)
    Gateway->>STT: Send audio data
    STT->>STT: Detect language
    STT->>STT: Transcribe to text
    STT->>Gateway: Return text + language
    Gateway->>AI: Process query (text, language)
    AI->>AI: Classify intent
    AI->>Content: Search relevant data
    Content->>Cache: Check cache
    Cache-->>Content: Return if cached
    Content->>Content: Query database if not cached
    Content->>AI: Return results
    AI->>AI: Generate response with LLM
    AI->>AI: Simplify language
    AI->>Gateway: Return simplified text
    Gateway->>TTS: Convert to speech
    TTS->>Cache: Check audio cache
    Cache-->>TTS: Return if cached
    TTS->>TTS: Synthesize if not cached
    TTS->>Gateway: Return audio
    Gateway->>Frontend: Return text + audio
    Frontend->>User: Display text & play audio
```

### Text Query Flow

```mermaid
sequenceDiagram
    participant User
    participant Frontend
    participant Gateway
    participant AI
    participant Content
    participant TTS
    
    User->>Frontend: Type query & submit
    Frontend->>Gateway: POST /api/v1/query/text
    Gateway->>AI: Process query
    AI->>Content: Search data
    Content->>AI: Return results
    AI->>AI: Generate & simplify response
    AI->>Gateway: Return text
    Gateway->>TTS: Convert to speech
    TTS->>Gateway: Return audio
    Gateway->>Frontend: Return text + audio
    Frontend->>User: Display & play
```

## Data Models

### Database Schema

```sql
-- Government Schemes Table
CREATE TABLE schemes (
    id UUID PRIMARY KEY,
    name_en VARCHAR(255) NOT NULL,
    name_hi VARCHAR(255) NOT NULL,
    description_en TEXT NOT NULL,
    description_hi TEXT NOT NULL,
    eligibility_criteria_en TEXT[] NOT NULL,
    eligibility_criteria_hi TEXT[] NOT NULL,
    benefits_en TEXT[] NOT NULL,
    benefits_hi TEXT[] NOT NULL,
    application_process_en TEXT[] NOT NULL,
    application_process_hi TEXT[] NOT NULL,
    category VARCHAR(50) NOT NULL,
    state VARCHAR(50),
    official_url VARCHAR(500),
    last_updated TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_schemes_category ON schemes(category);
CREATE INDEX idx_schemes_state ON schemes(state);
CREATE INDEX idx_schemes_updated ON schemes(last_updated);

-- Educational Resources Table
CREATE TABLE educational_resources (
    id UUID PRIMARY KEY,
    title_en VARCHAR(255) NOT NULL,
    title_hi VARCHAR(255) NOT NULL,
    description_en TEXT NOT NULL,
    description_hi TEXT NOT NULL,
    resource_type VARCHAR(50) NOT NULL,
    level VARCHAR(50) NOT NULL,
    cost VARCHAR(20) NOT NULL,
    url VARCHAR(500) NOT NULL,
    provider VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_resources_type ON educational_resources(resource_type);
CREATE INDEX idx_resources_level ON educational_resources(level);

-- Job Listings Table
CREATE TABLE job_listings (
    id UUID PRIMARY KEY,
    title_en VARCHAR(255) NOT NULL,
    title_hi VARCHAR(255) NOT NULL,
    description_en TEXT NOT NULL,
    description_hi TEXT NOT NULL,
    location VARCHAR(255) NOT NULL,
    job_type VARCHAR(50) NOT NULL,
    skills_required TEXT[] NOT NULL,
    education_required VARCHAR(100),
    contact_info TEXT NOT NULL,
    posted_date TIMESTAMP NOT NULL,
    expiry_date TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_jobs_location ON job_listings(location);
CREATE INDEX idx_jobs_type ON job_listings(job_type);
CREATE INDEX idx_jobs_posted ON job_listings(posted_date);

-- User Sessions Table (for analytics and context)
CREATE TABLE user_sessions (
    session_id UUID PRIMARY KEY,
    user_id UUID,
    language VARCHAR(10) NOT NULL,
    queries TEXT[] NOT NULL,
    started_at TIMESTAMP DEFAULT NOW(),
    last_activity TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_sessions_user ON user_sessions(user_id);
CREATE INDEX idx_sessions_started ON user_sessions(started_at);
```

### API Request/Response Models

```python
# Voice Query Request
class VoiceQueryRequest:
    audio_data: str  # Base64 encoded audio
    audio_format: str  # 'wav', 'mp3', 'ogg'
    session_id: str
    language_hint: Optional[str]  # 'hi' or 'en'

# Text Query Request
class TextQueryRequest:
    query: str
    language: str  # 'hi' or 'en'
    session_id: str

# Query Response
class QueryResponse:
    text: str  # Response text
    audio_url: str  # URL to audio file
    audio_data: Optional[str]  # Base64 audio (for low bandwidth)
    language: str
    related_items: List[RelatedItem]  # Schemes, resources, or jobs
    session_id: str
    
class RelatedItem:
    id: str
    title: str
    summary: str
    type: str  # 'scheme', 'resource', 'job'
```


## Speech Recognition and Text-to-Speech Pipeline

### STT Pipeline Architecture

```mermaid
graph LR
    A[Audio Input] --> B[Audio Preprocessing]
    B --> C[Format Conversion]
    C --> D[Language Detection]
    D --> E[STT API Call]
    E --> F[Confidence Check]
    F --> G{Confidence > 0.7?}
    G -->|Yes| H[Return Transcription]
    G -->|No| I[Request Retry]
```

**Audio Preprocessing**:
1. **Noise Reduction**: Remove background noise using spectral subtraction
2. **Normalization**: Adjust volume levels for consistent processing
3. **Format Conversion**: Convert to 16kHz mono WAV for optimal STT performance
4. **Compression**: Apply Opus codec for bandwidth-efficient transmission

**Language Detection**:
- Use first 3 seconds of audio for language identification
- Fallback to user's previous language preference if detection fails
- Support code-switching (mixed Hindi-English) by processing in dominant language

**Error Handling**:
- Confidence < 0.7: Ask user to repeat
- No speech detected: Prompt user to speak
- Timeout (>30s): Automatically stop recording
- Network error: Queue for retry with exponential backoff

### TTS Pipeline Architecture

```mermaid
graph LR
    A[Text Input] --> B[Text Preprocessing]
    B --> C[Language Check]
    C --> D[Check Cache]
    D --> E{Cached?}
    E -->|Yes| F[Return Cached Audio]
    E -->|No| G[TTS API Call]
    G --> H[Audio Optimization]
    H --> I[Store in Cache]
    I --> F
```

**Text Preprocessing**:
1. **Number Expansion**: "5000" → "five thousand" / "पांच हजार"
2. **Abbreviation Expansion**: "Dr." → "Doctor" / "डॉक्टर"
3. **Date Formatting**: "01/01/2024" → "first January twenty twenty four"
4. **SSML Markup**: Add pauses and emphasis for natural speech

**Voice Selection**:
- Hindi: Female voice (hi-IN-Wavenet-A) for warmth and clarity
- English: Female voice (en-IN-Wavenet-D) with Indian accent
- Configurable based on user preference

**Audio Optimization**:
- Primary: MP3 at 32kbps (good quality, low bandwidth)
- Fallback: OGG Opus at 24kbps (lower bandwidth)
- Streaming: Chunked transfer for faster perceived response

## AI Model Integration

### LLM Selection and Configuration

**Primary Model**: OpenAI GPT-4 or Google Gemini Pro

**Rationale**:
- Strong multilingual support (Hindi and English)
- Good at text simplification
- Reasonable API costs for hackathon
- Fast response times (<3 seconds)

**Configuration**:
```python
LLM_CONFIG = {
    "model": "gpt-4-turbo-preview",  # or "gemini-pro"
    "temperature": 0.3,  # Low for consistent, factual responses
    "max_tokens": 200,   # Keep responses concise
    "top_p": 0.9,
    "frequency_penalty": 0.3,  # Reduce repetition
    "presence_penalty": 0.1
}
```

### Prompt Templates

**Scheme Inquiry Prompt**:
```python
SCHEME_PROMPT = """
You are helping a {user_type} in rural India understand government schemes.
Respond in {language} using simple words (5th grade level).

User asked: {query}

Relevant schemes found:
{scheme_data}

Provide:
1. Which scheme helps them most (1 sentence)
2. What benefit they get (1 sentence)
3. Who can apply (simple criteria, 1-2 sentences)
4. How to apply (3-4 simple steps)

Use everyday words. Keep sentences under 15 words.
"""
```

**Eligibility Check Prompt**:
```python
ELIGIBILITY_PROMPT = """
User profile: {user_info}
Scheme: {scheme_name}
Eligibility criteria: {criteria}

In {language}, tell the user in simple words:
- Can they apply? (yes/no and why)
- What documents they need (list simply)
- Where to apply (simple location/method)

Use common words. Maximum 15 words per sentence.
"""
```

### Context Management

**Conversation Context**:
```python
class ConversationContext:
    session_id: str
    language: str
    query_history: List[str]
    intent_history: List[str]
    mentioned_entities: Dict[str, Any]
    user_preferences: Dict[str, Any]
    
    def add_turn(self, query: str, intent: str, entities: Dict):
        """Add new conversation turn."""
        self.query_history.append(query)
        self.intent_history.append(intent)
        self.mentioned_entities.update(entities)
    
    def get_context_summary(self) -> str:
        """Generate context summary for LLM."""
        return f"""
        Previous questions: {', '.join(self.query_history[-3:])}
        Topics discussed: {', '.join(set(self.intent_history))}
        User mentioned: {self.mentioned_entities}
        """
```

**Context Window**: Keep last 3 turns (6 messages) to maintain conversation flow while controlling token usage.

## Backend Design

### Technology Stack

- **Framework**: Python FastAPI (async, high performance)
- **Database**: PostgreSQL 15 (reliable, full-text search)
- **Cache**: Redis 7 (in-memory, fast)
- **Task Queue**: Celery with Redis (async processing)
- **API Documentation**: OpenAPI/Swagger (auto-generated)

### Service Architecture

```python
# Main application structure
app/
├── main.py                 # FastAPI application entry
├── api/
│   ├── routes/
│   │   ├── query.py       # Query endpoints
│   │   ├── schemes.py     # Scheme endpoints
│   │   ├── resources.py   # Resource endpoints
│   │   └── jobs.py        # Job endpoints
│   └── dependencies.py    # Shared dependencies
├── services/
│   ├── stt_service.py     # Speech-to-text
│   ├── tts_service.py     # Text-to-speech
│   ├── ai_service.py      # AI processing
│   ├── content_service.py # Content management
│   └── cache_service.py   # Caching logic
├── models/
│   ├── database.py        # SQLAlchemy models
│   └── schemas.py         # Pydantic schemas
├── core/
│   ├── config.py          # Configuration
│   ├── security.py        # Auth and security
│   └── logging.py         # Logging setup
└── utils/
    ├── text_utils.py      # Text processing
    └── audio_utils.py     # Audio processing
```

### API Endpoint Design

```python
# Query endpoints
@app.post("/api/v1/query/voice")
async def process_voice_query(
    request: VoiceQueryRequest,
    stt: STTService = Depends(get_stt_service),
    ai: AIService = Depends(get_ai_service),
    tts: TTSService = Depends(get_tts_service)
) -> QueryResponse:
    """Process voice query end-to-end."""
    # 1. Transcribe audio
    transcription = await stt.transcribe(request.audio_data)
    
    # 2. Process with AI
    response_text = await ai.process_query(
        transcription.text,
        transcription.language,
        request.session_id
    )
    
    # 3. Generate speech
    audio = await tts.synthesize(response_text, transcription.language)
    
    return QueryResponse(
        text=response_text,
        audio_url=audio.url,
        language=transcription.language,
        session_id=request.session_id
    )

@app.post("/api/v1/query/text")
async def process_text_query(
    request: TextQueryRequest,
    ai: AIService = Depends(get_ai_service),
    tts: TTSService = Depends(get_tts_service)
) -> QueryResponse:
    """Process text query."""
    response_text = await ai.process_query(
        request.query,
        request.language,
        request.session_id
    )
    
    audio = await tts.synthesize(response_text, request.language)
    
    return QueryResponse(
        text=response_text,
        audio_url=audio.url,
        language=request.language,
        session_id=request.session_id
    )

# Content endpoints
@app.get("/api/v1/schemes")
async def list_schemes(
    category: Optional[str] = None,
    state: Optional[str] = None,
    language: str = "en",
    content: ContentService = Depends(get_content_service)
) -> List[SchemeResponse]:
    """List government schemes with filters."""
    return await content.search_schemes(category, state, language)

@app.get("/api/v1/schemes/{scheme_id}")
async def get_scheme(
    scheme_id: str,
    language: str = "en",
    content: ContentService = Depends(get_content_service)
) -> SchemeDetailResponse:
    """Get detailed scheme information."""
    return await content.get_scheme_by_id(scheme_id, language)
```

### Error Handling Strategy

```python
class APIError(Exception):
    """Base API error."""
    def __init__(self, message: str, code: str, status_code: int = 500):
        self.message = message
        self.code = code
        self.status_code = status_code

class STTError(APIError):
    """Speech recognition failed."""
    pass

class AIProcessingError(APIError):
    """AI processing failed."""
    pass

@app.exception_handler(APIError)
async def api_error_handler(request: Request, exc: APIError):
    """Handle API errors with user-friendly messages."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "message": exc.message,
                "code": exc.code,
                "user_message": get_simple_error_message(exc.code)
            }
        }
    )

def get_simple_error_message(error_code: str) -> Dict[str, str]:
    """Get simplified error messages in both languages."""
    messages = {
        "STT_FAILED": {
            "en": "We could not hear you clearly. Please speak again.",
            "hi": "हम आपको साफ नहीं सुन पाए। कृपया फिर से बोलें।"
        },
        "NO_RESULTS": {
            "en": "We could not find information. Try asking differently.",
            "hi": "हमें जानकारी नहीं मिली। कृपया अलग तरह से पूछें।"
        }
    }
    return messages.get(error_code, messages["GENERIC_ERROR"])
```

## Frontend Design

### User Interface Principles

1. **Minimal Cognitive Load**: Maximum 5 options per screen
2. **Large Touch Targets**: Minimum 60px height for all interactive elements
3. **Visual Feedback**: Immediate response to all user actions
4. **Progressive Disclosure**: Show advanced options only when needed
5. **Consistent Layout**: Same structure across all screens

### Screen Designs

**Home Screen**:
```
┌─────────────────────────────┐
│  AI Community Assistant     │
│  [🇮🇳 हिंदी | English 🇬🇧]   │
├─────────────────────────────┤
│                             │
│      [  🎤  ]               │
│   Tap to Speak              │
│   बोलने के लिए दबाएं        │
│                             │
├─────────────────────────────┤
│  Or type your question:     │
│  [________________]  [Send] │
├─────────────────────────────┤
│  Quick Help:                │
│  [📋 Schemes] [📚 Education]│
│  [💼 Jobs]    [❓ Help]     │
└─────────────────────────────┘
```

**Recording Screen**:
```
┌─────────────────────────────┐
│  Listening...               │
│  सुन रहे हैं...              │
├─────────────────────────────┤
│                             │
│      [  🔴  ]               │
│   ●●●●●●●●                  │
│   (animated waveform)       │
│                             │
│   [Stop] [Cancel]           │
└─────────────────────────────┘
```

**Response Screen**:
```
┌─────────────────────────────┐
│  [🔊 Play Again] [🏠 Home]  │
├─────────────────────────────┤
│  Your Question:             │
│  "मुझे खेती के लिए योजना    │
│   बताएं"                    │
├─────────────────────────────┤
│  Answer:                    │
│  किसान सम्मान निधि योजना    │
│  आपके लिए अच्छी है। इसमें   │
│  सरकार हर साल 6000 रुपये    │
│  देती है...                 │
│                             │
│  [📋 More Details]          │
│  [❓ Ask More]              │
└─────────────────────────────┘
```

### React Component Structure

```typescript
// Main App Component
function App() {
  const [language, setLanguage] = useState('hi');
  const [sessionId] = useState(generateSessionId());
  
  return (
    <LanguageProvider value={language}>
      <SessionProvider value={sessionId}>
        <Router>
          <Route path="/" component={HomeScreen} />
          <Route path="/query" component={QueryScreen} />
          <Route path="/response" component={ResponseScreen} />
          <Route path="/schemes" component={SchemesScreen} />
        </Router>
      </SessionProvider>
    </LanguageProvider>
  );
}

// Voice Recording Component
function VoiceRecorder({ onRecordingComplete }) {
  const [isRecording, setIsRecording] = useState(false);
  const [audioData, setAudioData] = useState(null);
  
  const startRecording = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const recorder = new MediaRecorder(stream);
    // Recording logic...
  };
  
  return (
    <div className="voice-recorder">
      <button 
        className="mic-button"
        onClick={startRecording}
        aria-label="Tap to speak"
      >
        🎤
      </button>
    </div>
  );
}

// Response Display Component
function ResponseDisplay({ response }) {
  const audioRef = useRef(null);
  
  useEffect(() => {
    // Auto-play audio when response loads
    if (response.audio_url) {
      audioRef.current.play();
    }
  }, [response]);
  
  return (
    <div className="response-container">
      <audio ref={audioRef} src={response.audio_url} />
      <div className="response-text">
        {response.text}
      </div>
      <button onClick={() => audioRef.current.play()}>
        🔊 Play Again
      </button>
    </div>
  );
}
```

### CSS Design System

```css
/* Design tokens */
:root {
  --primary-color: #2563eb;
  --secondary-color: #16a34a;
  --text-primary: #1f2937;
  --text-secondary: #6b7280;
  --background: #ffffff;
  --surface: #f3f4f6;
  
  --touch-target-min: 60px;
  --spacing-unit: 8px;
  --border-radius: 12px;
  
  --font-size-large: 24px;
  --font-size-medium: 18px;
  --font-size-small: 16px;
}

/* Large touch targets */
.button {
  min-height: var(--touch-target-min);
  min-width: var(--touch-target-min);
  padding: calc(var(--spacing-unit) * 2);
  font-size: var(--font-size-medium);
  border-radius: var(--border-radius);
  border: none;
  cursor: pointer;
  transition: all 0.2s;
}

.button:active {
  transform: scale(0.95);
  background-color: var(--primary-color);
}

/* Microphone button */
.mic-button {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  background: linear-gradient(135deg, #2563eb, #1d4ed8);
  font-size: 48px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.mic-button.recording {
  background: linear-gradient(135deg, #dc2626, #b91c1c);
  animation: pulse 1.5s infinite;
}

@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.05); }
}
```

### Progressive Web App Configuration

```json
{
  "name": "AI Community Assistant",
  "short_name": "Community AI",
  "description": "Access government schemes and resources",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "theme_color": "#2563eb",
  "icons": [
    {
      "src": "/icon-192.png",
      "sizes": "192x192",
      "type": "image/png"
    },
    {
      "src": "/icon-512.png",
      "sizes": "512x512",
      "type": "image/png"
    }
  ],
  "lang": "hi",
  "dir": "ltr",
  "orientation": "portrait"
}
```

### Service Worker for Offline Support

```javascript
// service-worker.js
const CACHE_NAME = 'community-ai-v1';
const OFFLINE_URLS = [
  '/',
  '/offline.html',
  '/styles.css',
  '/app.js',
  '/icon-192.png'
];

// Cache static assets on install
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return cache.addAll(OFFLINE_URLS);
    })
  );
});

// Serve from cache, fallback to network
self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request).then((response) => {
      return response || fetch(event.request);
    }).catch(() => {
      // Return offline page for navigation requests
      if (event.request.mode === 'navigate') {
        return caches.match('/offline.html');
      }
    })
  );
});
```


## Scalability Considerations

### Horizontal Scaling Strategy

**Stateless Services**: All backend services are stateless, enabling easy horizontal scaling:
- API Gateway: Scale based on request rate
- STT/TTS Services: Scale based on audio processing queue length
- AI Processing: Scale based on LLM API latency
- Content Service: Scale based on database query load

**Load Balancing**:
```
                    [Load Balancer]
                          |
        +-----------------+-----------------+
        |                 |                 |
    [API-1]           [API-2]           [API-3]
        |                 |                 |
    [Redis Cluster] ← → [Redis Cluster]
        |                 |                 |
    [PostgreSQL Primary] → [Read Replicas]
```

**Database Scaling**:
- **Write Operations**: Single primary PostgreSQL instance
- **Read Operations**: Multiple read replicas for query distribution
- **Connection Pooling**: PgBouncer for efficient connection management
- **Partitioning**: Partition schemes table by state for faster queries

**Caching Strategy**:
- **Redis Cluster**: 3-node cluster with replication
- **Cache Hit Ratio Target**: >80% for scheme queries
- **Eviction Policy**: LRU (Least Recently Used)
- **Cache Warming**: Pre-load popular schemes on deployment

### Performance Targets

| Metric | Target | Measurement |
|--------|--------|-------------|
| API Response Time (p95) | <5s | End-to-end query processing |
| STT Latency | <3s | Audio to text conversion |
| TTS Latency | <2s | Text to audio synthesis |
| Database Query Time | <100ms | Content retrieval |
| Cache Hit Ratio | >80% | Redis cache effectiveness |
| Concurrent Users | 1000+ | Simultaneous active sessions |
| Audio Compression | <50KB/response | Bandwidth optimization |

### Cost Optimization

**API Usage Optimization**:
- Cache TTS audio for common responses (reduce API calls by 60%)
- Batch STT requests when possible
- Use cheaper LLM models for simple queries (GPT-3.5 vs GPT-4)
- Implement request deduplication

**Infrastructure Costs** (Estimated for hackathon):
- Cloud hosting: $0 (free tier: Vercel/Railway/Render)
- Database: $0 (free tier: Supabase/Neon)
- Redis: $0 (free tier: Upstash/Redis Cloud)
- STT/TTS: ~$20 (Google Cloud free tier + minimal usage)
- LLM API: ~$30 (OpenAI/Gemini with caching)
- **Total**: ~$50 for hackathon demo

## Accessibility and Localization Design

### Accessibility Features

**WCAG 2.1 Level AA Compliance**:
1. **Perceivable**:
   - High contrast ratios (4.5:1 minimum)
   - Large text sizes (minimum 16px)
   - Audio alternatives for all text content
   - Visual feedback for audio playback

2. **Operable**:
   - Large touch targets (60px minimum)
   - Keyboard navigation support
   - No time limits on interactions
   - Clear focus indicators

3. **Understandable**:
   - Simple language (5th grade level)
   - Consistent navigation
   - Clear error messages
   - Predictable behavior

4. **Robust**:
   - Semantic HTML
   - ARIA labels for screen readers
   - Works across devices and browsers
   - Graceful degradation

**Screen Reader Support**:
```html
<button 
  aria-label="Tap to speak your question in Hindi or English"
  aria-pressed="false"
  role="button"
>
  🎤 Speak
</button>

<div 
  role="region" 
  aria-live="polite" 
  aria-label="Response from assistant"
>
  {response.text}
</div>
```

### Localization Architecture

**Translation Management**:
```typescript
// i18n configuration
const translations = {
  en: {
    home: {
      title: "AI Community Assistant",
      tapToSpeak: "Tap to Speak",
      typeQuestion: "Or type your question",
      quickHelp: "Quick Help"
    },
    schemes: {
      title: "Government Schemes",
      eligibility: "Who can apply",
      benefits: "Benefits",
      howToApply: "How to apply"
    }
  },
  hi: {
    home: {
      title: "एआई सामुदायिक सहायक",
      tapToSpeak: "बोलने के लिए दबाएं",
      typeQuestion: "या अपना सवाल लिखें",
      quickHelp: "त्वरित सहायता"
    },
    schemes: {
      title: "सरकारी योजनाएं",
      eligibility: "कौन आवेदन कर सकता है",
      benefits: "लाभ",
      howToApply: "आवेदन कैसे करें"
    }
  }
};

// Usage
function useTranslation() {
  const { language } = useLanguage();
  return (key: string) => {
    const keys = key.split('.');
    let value = translations[language];
    for (const k of keys) {
      value = value[k];
    }
    return value;
  };
}
```

**Content Localization**:
- All database content stored in both Hindi and English
- API returns content in requested language
- Fallback to English if Hindi translation unavailable
- Numbers and dates formatted according to Indian conventions

**Cultural Considerations**:
- Use Indian English spellings and terminology
- Respect religious and cultural sensitivities
- Use familiar examples (crops, festivals, local context)
- Avoid Western-centric references

## Security and Privacy

### Security Measures

**Authentication** (Optional for MVP):
```python
# Simple session-based auth for analytics
class SessionManager:
    def create_session(self) -> str:
        """Create anonymous session ID."""
        return str(uuid.uuid4())
    
    def validate_session(self, session_id: str) -> bool:
        """Check if session is valid."""
        return redis.exists(f"session:{session_id}")
```

**Data Protection**:
1. **Encryption in Transit**: TLS 1.3 for all API communications
2. **Encryption at Rest**: Database encryption for sensitive data
3. **Audio Data**: Not stored permanently, deleted after processing
4. **Personal Information**: Minimal collection, explicit consent required

**API Security**:
```python
# Rate limiting
@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    client_ip = request.client.host
    key = f"rate_limit:{client_ip}"
    
    requests = redis.incr(key)
    if requests == 1:
        redis.expire(key, 60)  # 1 minute window
    
    if requests > 100:  # 100 requests per minute
        raise HTTPException(status_code=429, detail="Too many requests")
    
    return await call_next(request)

# Input validation
class QueryValidator:
    MAX_AUDIO_SIZE = 10 * 1024 * 1024  # 10MB
    MAX_TEXT_LENGTH = 500
    
    def validate_audio(self, audio_data: bytes):
        if len(audio_data) > self.MAX_AUDIO_SIZE:
            raise ValidationError("Audio file too large")
    
    def validate_text(self, text: str):
        if len(text) > self.MAX_TEXT_LENGTH:
            raise ValidationError("Text too long")
        # Sanitize input to prevent injection
        return bleach.clean(text)
```

**Privacy Compliance**:
- **Data Minimization**: Collect only necessary information
- **User Consent**: Clear consent for data collection
- **Right to Deletion**: Users can request data deletion
- **Transparency**: Clear privacy policy in simple language
- **No Third-Party Sharing**: User data not shared without consent

### Content Security

**Input Sanitization**:
```python
def sanitize_user_input(text: str) -> str:
    """Remove potentially harmful content."""
    # Remove HTML tags
    text = bleach.clean(text, tags=[], strip=True)
    # Remove SQL injection attempts
    text = text.replace("'", "").replace(";", "")
    # Limit length
    return text[:500]
```

**Output Filtering**:
```python
def filter_ai_response(response: str) -> str:
    """Ensure AI response is appropriate."""
    # Check for inappropriate content
    if contains_inappropriate_content(response):
        return "I cannot provide that information. Please ask something else."
    return response
```

## Deployment Architecture

### Infrastructure Setup

**Cloud Provider**: Railway / Render / Vercel (free tier for hackathon)

**Deployment Diagram**:
```mermaid
graph TB
    subgraph "Frontend"
        Vercel[Vercel CDN]
    end
    
    subgraph "Backend Services"
        Railway[Railway Container]
        API[FastAPI App]
        Worker[Celery Worker]
    end
    
    subgraph "Data Layer"
        Supabase[(Supabase PostgreSQL)]
        Upstash[Upstash Redis]
    end
    
    subgraph "External APIs"
        Google[Google Cloud STT/TTS]
        OpenAI[OpenAI API]
    end
    
    Users --> Vercel
    Vercel --> Railway
    Railway --> API
    API --> Worker
    API --> Supabase
    API --> Upstash
    Worker --> Google
    Worker --> OpenAI
```

**Container Configuration**:
```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Environment Configuration**:
```bash
# .env
DATABASE_URL=postgresql://user:pass@host:5432/db
REDIS_URL=redis://host:6379
OPENAI_API_KEY=sk-...
GOOGLE_CLOUD_CREDENTIALS=...
ENVIRONMENT=production
LOG_LEVEL=info
```

### CI/CD Pipeline

```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Run tests
        run: |
          pip install -r requirements.txt
          pytest
      
      - name: Deploy to Railway
        run: |
          railway up
        env:
          RAILWAY_TOKEN: ${{ secrets.RAILWAY_TOKEN }}
```

### Monitoring and Logging

**Logging Strategy**:
```python
import logging
from pythonjsonlogger import jsonlogger

# Structured logging
logger = logging.getLogger()
handler = logging.StreamHandler()
formatter = jsonlogger.JsonFormatter()
handler.setFormatter(formatter)
logger.addHandler(handler)

# Log important events
logger.info("Query processed", extra={
    "session_id": session_id,
    "language": language,
    "intent": intent,
    "response_time_ms": response_time,
    "cache_hit": cache_hit
})
```

**Health Checks**:
```python
@app.get("/api/v1/health")
async def health_check():
    """Health check endpoint."""
    checks = {
        "api": "healthy",
        "database": await check_database(),
        "redis": await check_redis(),
        "stt_api": await check_external_api("stt"),
        "tts_api": await check_external_api("tts"),
        "llm_api": await check_external_api("llm")
    }
    
    all_healthy = all(v == "healthy" for v in checks.values())
    status_code = 200 if all_healthy else 503
    
    return JSONResponse(
        status_code=status_code,
        content={"status": "healthy" if all_healthy else "degraded", "checks": checks}
    )
```

**Error Tracking**: Use Sentry for error monitoring (free tier)

```python
import sentry_sdk

sentry_sdk.init(
    dsn="https://...",
    environment="production",
    traces_sample_rate=0.1
)
```


## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Language Response Matching

*For any* user query in a specific language (Hindi or English), the system response should be in the same language as the input query.

**Validates: Requirements 1.1, 1.2**

### Property 2: Language Switching Preservation

*For any* session where a user switches from one language to another, all subsequent responses should be in the new language until another switch occurs.

**Validates: Requirements 1.3**

### Property 3: Dominant Language Detection

*For any* query containing mixed Hindi and English words, the response language should match the language that comprises more than 50% of the input words.

**Validates: Requirements 1.4**

### Property 4: STT Performance Bound

*For any* audio input of valid format and duration (≤30 seconds), the speech-to-text conversion should complete within 3 seconds.

**Validates: Requirements 2.1**

### Property 5: TTS Performance Bound

*For any* text response, the text-to-speech conversion should complete within 2 seconds.

**Validates: Requirements 2.2**

### Property 6: Low Confidence Retry Request

*For any* speech transcription with confidence score below 0.7, the system should request the user to repeat their input rather than processing the low-confidence transcription.

**Validates: Requirements 2.3**

### Property 7: Text Simplification Compliance

*For any* system-generated response text, all sentences should be maximum 15 words in length, use only common vocabulary (5th grade reading level), and avoid technical jargon or bureaucratic terms.

**Validates: Requirements 3.1, 3.2, 3.3, 3.4**

### Property 8: Number Format Conversion

*For any* response containing numeric values or dates, all numbers should be presented in spoken word format (e.g., "5000" → "five thousand", "01/01/2024" → "first January twenty twenty four").

**Validates: Requirements 3.5**

### Property 9: Content Retrieval Relevance

*For any* user query about schemes, educational resources, or jobs, the system should return only results that match the query intent and contain relevant keywords.

**Validates: Requirements 4.1, 5.1, 6.1**

### Property 10: Scheme Information Completeness

*For any* government scheme returned by the system, the response should include all of: eligibility criteria, benefits, and application process.

**Validates: Requirements 4.2**

### Property 11: Eligibility Explanation Simplicity

*For any* eligibility explanation, the text should meet simplification criteria (5th grade reading level, max 15 words per sentence).

**Validates: Requirements 4.3**

### Property 12: Scheme Update Metadata

*For any* scheme information displayed, the last update date should be included in the response.

**Validates: Requirements 4.5**

### Property 13: Affordable Resource Inclusion

*For any* educational resource search results, at least one result should be marked as "free" or "low-cost" if such resources exist in the database.

**Validates: Requirements 5.2**

### Property 14: Bilingual Resource Availability

*For any* educational resource in the database, both Hindi and English versions of the title and description should be present.

**Validates: Requirements 5.5**

### Property 15: Job Information Completeness

*For any* job listing returned by the system, the response should include all of: job type, location, required skills, and contact details.

**Validates: Requirements 6.2**

### Property 16: Search Filter Application

*For any* search query with specified filters (location, education level, job type, etc.), all returned results should match the specified filter criteria.

**Validates: Requirements 5.4, 6.4**

### Property 17: Audio Compression on Low Bandwidth

*For any* request made on a connection with bandwidth below 1 Mbps, both voice input and voice output should be compressed to reduce data size by at least 40%.

**Validates: Requirements 7.1**

### Property 18: Cache Hit for Repeated Queries

*For any* query that has been made previously in the same session or by any user in the last 24 hours, the second request should be served from cache rather than reprocessing.

**Validates: Requirements 7.4**

### Property 19: Query Retry on Connection Restore

*For any* query submitted while offline, when the connection is restored, the system should automatically retry sending the query to the server.

**Validates: Requirements 7.5**

### Property 20: Minimum Button Size

*For any* interactive button or touch target in the user interface, the height should be at least 60 pixels.

**Validates: Requirements 8.1**

### Property 21: Icon Label Pairing

*For any* icon used in the interface, a text label should be present alongside or below the icon.

**Validates: Requirements 8.2**

### Property 22: Maximum Options Per Screen

*For any* screen in the application, the number of interactive options or choices should not exceed 5.

**Validates: Requirements 8.3**

### Property 23: Visual Interaction Feedback

*For any* user interaction with a UI element (button press, input focus), a visual state change should occur within 100ms (color change, animation, or highlight).

**Validates: Requirements 8.4**

### Property 24: Intent Classification Performance

*For any* user query, the AI model should classify the intent (scheme, education, job, general) within 2 seconds.

**Validates: Requirements 9.1**

### Property 25: Ambiguity Clarification

*For any* query that matches multiple intents with similar confidence scores (difference <0.2), the system should ask a clarifying question in simple language rather than guessing the intent.

**Validates: Requirements 9.2**

### Property 26: Fallback Suggestions

*For any* query that cannot be answered (no matching content found), the system should provide at least 2 alternative question suggestions or related topics.

**Validates: Requirements 9.4, 15.4**

### Property 27: Context Preservation

*For any* follow-up question in a session, the system should have access to the previous 3 query-response pairs and use them to interpret the current query.

**Validates: Requirements 9.5**

### Property 28: Audio Data Deletion

*For any* voice input recording, the audio data should be deleted from storage within 1 hour after the session ends.

**Validates: Requirements 10.2**

### Property 29: Input Mode Equivalence

*For any* query text, submitting it via voice input (after STT) should produce an equivalent response to submitting the same text via text input.

**Validates: Requirements 11.2**

### Property 30: Dual Output Format

*For any* system response, both text and audio versions should be provided to the user.

**Validates: Requirements 11.3**

### Property 31: Mode Switching Flexibility

*For any* session, a user should be able to alternate between voice and text input modes across consecutive queries without errors.

**Validates: Requirements 11.5**

### Property 32: Offline Query Synchronization

*For any* queries saved while offline, when connection is restored, all saved queries should be transmitted to the server within 30 seconds.

**Validates: Requirements 12.4**

### Property 33: Indian Date Format

*For any* date displayed in the system, the format should be DD/MM/YYYY (day/month/year) rather than MM/DD/YYYY.

**Validates: Requirements 13.3**

### Property 34: Respectful Address Forms

*For any* Hindi response, the system should use the respectful "आप" (aap) form rather than the informal "तुम" (tum) form when addressing the user.

**Validates: Requirements 13.4**

### Property 35: Query Response Time

*For any* user query under normal system load, an initial response (text or loading indicator) should be provided within 5 seconds.

**Validates: Requirements 14.1**

### Property 36: Loading Indicator Display

*For any* operation that takes longer than 2 seconds to complete, a loading indicator should be displayed to the user.

**Validates: Requirements 14.2**

### Property 37: Error Message Simplicity

*For any* error that occurs, the error message displayed to the user should meet simplification criteria (5th grade reading level, max 15 words per sentence, no technical jargon).

**Validates: Requirements 15.1**

### Property 38: Recognition Failure Examples

*For any* voice input that cannot be understood (confidence <0.5), the system should provide at least 2 example phrases the user can try.

**Validates: Requirements 15.2**

### Property 39: Help Accessibility

*For any* screen in the application, a help button or option should be visible and accessible.

**Validates: Requirements 15.5**

## Error Handling

### Error Categories and Responses

**1. Speech Recognition Errors**:
```python
class STTErrorHandler:
    def handle_low_confidence(self, confidence: float) -> ErrorResponse:
        """Handle low confidence transcription."""
        if confidence < 0.5:
            return ErrorResponse(
                message_en="We could not hear you clearly. Please speak again.",
                message_hi="हम आपको साफ नहीं सुन पाए। कृपया फिर से बोलें।",
                action="retry",
                examples=["Tell me about PM Kisan scheme", "मुझे शिक्षा योजना बताएं"]
            )
        elif confidence < 0.7:
            return ErrorResponse(
                message_en="We are not sure we heard correctly. Please confirm or speak again.",
                message_hi="हमें यकीन नहीं है कि हमने सही सुना। कृपया पुष्टि करें या फिर से बोलें।",
                action="confirm",
                transcription=self.best_guess
            )
    
    def handle_no_speech(self) -> ErrorResponse:
        """Handle no speech detected."""
        return ErrorResponse(
            message_en="We did not hear anything. Please tap the button and speak.",
            message_hi="हमें कुछ सुनाई नहीं दिया। कृपया बटन दबाएं और बोलें।",
            action="retry"
        )
    
    def handle_timeout(self) -> ErrorResponse:
        """Handle recording timeout."""
        return ErrorResponse(
            message_en="Recording stopped. Your question was too long. Please ask in shorter sentences.",
            message_hi="रिकॉर्डिंग बंद हो गई। आपका सवाल बहुत लंबा था। कृपया छोटे वाक्यों में पूछें।",
            action="retry"
        )
```

**2. Network Errors**:
```python
class NetworkErrorHandler:
    def handle_connection_lost(self, query: str) -> ErrorResponse:
        """Handle lost connection."""
        self.save_query_for_retry(query)
        return ErrorResponse(
            message_en="Internet connection lost. We saved your question and will try again when connected.",
            message_hi="इंटरनेट कनेक्शन टूट गया। हमने आपका सवाल सहेज लिया है और कनेक्ट होने पर फिर कोशिश करेंगे।",
            action="queue_retry",
            icon="📡"
        )
    
    def handle_slow_connection(self) -> ErrorResponse:
        """Handle slow connection."""
        return ErrorResponse(
            message_en="Internet is slow. This may take a bit longer.",
            message_hi="इंटरनेट धीमा है। इसमें थोड़ा समय लग सकता है।",
            action="continue",
            show_progress=True
        )
    
    def handle_timeout(self) -> ErrorResponse:
        """Handle request timeout."""
        return ErrorResponse(
            message_en="Request took too long. Please try again.",
            message_hi="अनुरोध में बहुत समय लगा। कृपया फिर से प्रयास करें।",
            action="retry"
        )
```

**3. Content Not Found Errors**:
```python
class ContentErrorHandler:
    def handle_no_results(self, query: str, intent: str) -> ErrorResponse:
        """Handle no search results."""
        suggestions = self.get_related_suggestions(intent)
        return ErrorResponse(
            message_en=f"We could not find information about '{query}'. Try asking about these:",
            message_hi=f"हमें '{query}' के बारे में जानकारी नहीं मिली। इनके बारे में पूछें:",
            action="suggest",
            suggestions=suggestions
        )
    
    def handle_ambiguous_query(self, query: str, possible_intents: List[str]) -> ErrorResponse:
        """Handle ambiguous query."""
        return ErrorResponse(
            message_en="Your question could mean different things. What do you want to know about?",
            message_hi="आपके सवाल के कई मतलब हो सकते हैं। आप किसके बारे में जानना चाहते हैं?",
            action="clarify",
            options=self.format_intent_options(possible_intents)
        )
```

**4. System Errors**:
```python
class SystemErrorHandler:
    def handle_ai_error(self) -> ErrorResponse:
        """Handle AI processing error."""
        return ErrorResponse(
            message_en="We had trouble understanding. Please ask your question differently.",
            message_hi="हमें समझने में परेशानी हुई। कृपया अपना सवाल अलग तरह से पूछें।",
            action="retry"
        )
    
    def handle_database_error(self) -> ErrorResponse:
        """Handle database error."""
        return ErrorResponse(
            message_en="We are having technical problems. Please try again in a few minutes.",
            message_hi="हमें तकनीकी समस्या हो रही है। कृपया कुछ मिनट में फिर कोशिश करें।",
            action="retry_later"
        )
    
    def handle_rate_limit(self) -> ErrorResponse:
        """Handle rate limiting."""
        return ErrorResponse(
            message_en="You are asking too many questions too quickly. Please wait a moment.",
            message_hi="आप बहुत जल्दी-जल्दी सवाल पूछ रहे हैं। कृपया थोड़ा इंतजार करें।",
            action="wait",
            wait_seconds=30
        )
```

### Error Recovery Strategies

**Retry Logic**:
```python
class RetryStrategy:
    def __init__(self):
        self.max_retries = 3
        self.base_delay = 1  # seconds
    
    async def retry_with_backoff(self, operation, *args, **kwargs):
        """Retry operation with exponential backoff."""
        for attempt in range(self.max_retries):
            try:
                return await operation(*args, **kwargs)
            except RetryableError as e:
                if attempt == self.max_retries - 1:
                    raise
                delay = self.base_delay * (2 ** attempt)
                await asyncio.sleep(delay)
        
    def should_retry(self, error: Exception) -> bool:
        """Determine if error is retryable."""
        retryable_errors = [
            NetworkTimeout,
            ServiceUnavailable,
            RateLimitError
        ]
        return any(isinstance(error, err_type) for err_type in retryable_errors)
```

**Graceful Degradation**:
```python
class GracefulDegradation:
    async def process_query_with_fallback(self, query: str, language: str):
        """Process query with fallback options."""
        try:
            # Try primary AI service (OpenAI/Gemini)
            return await self.ai_service.process(query, language)
        except AIServiceError:
            try:
                # Fallback to simpler keyword matching
                return await self.keyword_matcher.process(query, language)
            except KeywordMatchError:
                # Final fallback to cached FAQs
                return await self.faq_matcher.find_closest(query, language)
```

## Testing Strategy

### Dual Testing Approach

The AI Community Access Assistant requires both unit testing and property-based testing for comprehensive coverage:

**Unit Tests**: Focus on specific examples, edge cases, and integration points
**Property Tests**: Verify universal properties across all inputs using randomized testing

### Property-Based Testing Configuration

**Testing Library**: Use `hypothesis` for Python backend and `fast-check` for TypeScript frontend

**Configuration**:
```python
# pytest configuration for property tests
from hypothesis import given, settings, strategies as st

# Run each property test with minimum 100 iterations
@settings(max_examples=100, deadline=5000)  # 5 second timeout per example
```

**Test Tagging**: Each property test must reference its design document property:
```python
@pytest.mark.property
@pytest.mark.feature("ai-community-access-assistant")
def test_property_1_language_response_matching():
    """
    Feature: ai-community-access-assistant
    Property 1: For any user query in a specific language (Hindi or English),
    the system response should be in the same language as the input query.
    """
    pass
```

### Property Test Examples

**Property 1: Language Response Matching**:
```python
@given(
    query=st.text(min_size=5, max_size=100),
    language=st.sampled_from(['hi', 'en'])
)
@settings(max_examples=100)
def test_language_response_matching(query, language):
    """
    Feature: ai-community-access-assistant, Property 1
    """
    # Process query
    response = process_query(query, language)
    
    # Verify response language matches input language
    detected_language = detect_language(response.text)
    assert detected_language == language
```

**Property 7: Text Simplification Compliance**:
```python
@given(
    response_text=st.text(min_size=20, max_size=500)
)
@settings(max_examples=100)
def test_text_simplification_compliance(response_text):
    """
    Feature: ai-community-access-assistant, Property 7
    """
    # Simplify the text
    simplified = simplify_text(response_text)
    
    # Check all sentences are max 15 words
    sentences = split_sentences(simplified)
    for sentence in sentences:
        word_count = len(sentence.split())
        assert word_count <= 15, f"Sentence has {word_count} words: {sentence}"
    
    # Check reading level
    reading_level = calculate_flesch_kincaid_grade(simplified)
    assert reading_level <= 5, f"Reading level {reading_level} exceeds 5th grade"
    
    # Check no jargon
    jargon_words = find_jargon(simplified)
    assert len(jargon_words) == 0, f"Found jargon: {jargon_words}"
```

**Property 16: Search Filter Application**:
```python
@given(
    query=st.text(min_size=3, max_size=50),
    location=st.sampled_from(['Delhi', 'Mumbai', 'Bangalore', 'Rural UP']),
    job_type=st.sampled_from(['full-time', 'part-time', 'contract'])
)
@settings(max_examples=100)
def test_search_filter_application(query, location, job_type):
    """
    Feature: ai-community-access-assistant, Property 16
    """
    # Search with filters
    results = search_jobs(query, location=location, job_type=job_type)
    
    # Verify all results match filters
    for job in results:
        assert job.location == location, f"Job location {job.location} doesn't match filter {location}"
        assert job.job_type == job_type, f"Job type {job.job_type} doesn't match filter {job_type}"
```

**Property 20: Minimum Button Size**:
```python
@given(
    button_element=st.sampled_from(get_all_buttons_from_ui())
)
@settings(max_examples=100)
def test_minimum_button_size(button_element):
    """
    Feature: ai-community-access-assistant, Property 20
    """
    # Get computed height
    height = get_computed_height(button_element)
    
    # Verify minimum 60px
    assert height >= 60, f"Button height {height}px is less than minimum 60px"
```

### Unit Test Examples

**STT Service Tests**:
```python
def test_stt_converts_hindi_audio():
    """Test STT with Hindi audio sample."""
    audio = load_test_audio('hindi_sample.wav')
    result = stt_service.transcribe(audio, language_hint='hi')
    
    assert result.text == "मुझे किसान योजना के बारे में बताएं"
    assert result.language == 'hi'
    assert result.confidence > 0.7

def test_stt_handles_empty_audio():
    """Test STT with empty/silent audio."""
    audio = generate_silence(duration=2)
    
    with pytest.raises(NoSpeechDetectedError):
        stt_service.transcribe(audio)

def test_stt_requests_retry_on_low_confidence():
    """Test STT requests retry for low confidence."""
    audio = load_test_audio('noisy_sample.wav')
    result = stt_service.transcribe(audio)
    
    if result.confidence < 0.7:
        assert result.action == 'retry'
        assert result.message is not None
```

**Text Simplification Tests**:
```python
def test_simplifier_replaces_complex_words():
    """Test vocabulary replacement."""
    text = "The beneficiary must submit documentation for eligibility verification."
    simplified = simplifier.simplify(text, language='en')
    
    assert "beneficiary" not in simplified
    assert "documentation" not in simplified
    assert "person who gets help" in simplified or "papers" in simplified

def test_simplifier_splits_long_sentences():
    """Test sentence splitting."""
    text = "The government provides financial assistance to farmers who own less than 2 hectares of land and belong to economically weaker sections of society."
    simplified = simplifier.simplify(text, language='en')
    
    sentences = split_sentences(simplified)
    assert len(sentences) >= 2
    for sentence in sentences:
        assert len(sentence.split()) <= 15

def test_simplifier_converts_numbers_to_words():
    """Test number formatting."""
    text = "You will receive 6000 rupees per year."
    simplified = simplifier.simplify(text, language='en')
    
    assert "6000" not in simplified
    assert "six thousand" in simplified.lower()
```

**Content Service Tests**:
```python
def test_search_schemes_returns_relevant_results():
    """Test scheme search relevance."""
    results = content_service.search_schemes("farming", category="agriculture")
    
    assert len(results) > 0
    for scheme in results:
        assert scheme.category == "agriculture"
        assert "farm" in scheme.description_en.lower() or "agricult" in scheme.description_en.lower()

def test_get_scheme_includes_all_required_fields():
    """Test scheme completeness."""
    scheme = content_service.get_scheme_by_id("pm-kisan")
    
    assert scheme.eligibility_criteria is not None
    assert len(scheme.eligibility_criteria) > 0
    assert scheme.benefits is not None
    assert len(scheme.benefits) > 0
    assert scheme.application_process is not None
    assert len(scheme.application_process) > 0

def test_schemes_have_bilingual_content():
    """Test bilingual support."""
    scheme = content_service.get_scheme_by_id("pm-kisan")
    
    assert scheme.name_en is not None
    assert scheme.name_hi is not None
    assert scheme.description_en is not None
    assert scheme.description_hi is not None
```

**Integration Tests**:
```python
@pytest.mark.integration
async def test_end_to_end_voice_query():
    """Test complete voice query flow."""
    # Load test audio
    audio = load_test_audio('hindi_query.wav')
    
    # Submit voice query
    response = await api_client.post('/api/v1/query/voice', data={
        'audio_data': base64.b64encode(audio),
        'audio_format': 'wav',
        'session_id': 'test-session'
    })
    
    # Verify response
    assert response.status_code == 200
    data = response.json()
    assert 'text' in data
    assert 'audio_url' in data
    assert data['language'] == 'hi'
    
    # Verify audio is accessible
    audio_response = await api_client.get(data['audio_url'])
    assert audio_response.status_code == 200

@pytest.mark.integration
async def test_offline_mode_with_cached_data():
    """Test offline functionality."""
    # First, make request online to populate cache
    await api_client.get('/api/v1/schemes/pm-kisan')
    
    # Simulate offline mode
    with offline_mode():
        # Should still be able to access cached scheme
        response = await api_client.get('/api/v1/schemes/pm-kisan')
        assert response.status_code == 200
        assert response.headers.get('X-Cache-Hit') == 'true'
```

### Test Coverage Goals

- **Unit Test Coverage**: Minimum 80% code coverage
- **Property Test Coverage**: All 39 correctness properties implemented
- **Integration Test Coverage**: All major user flows (voice query, text query, scheme search, offline mode)
- **Performance Test Coverage**: All performance-critical paths (STT, TTS, AI processing)

### Continuous Testing

```yaml
# .github/workflows/test.yml
name: Test Suite

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest hypothesis pytest-cov
      
      - name: Run unit tests
        run: pytest tests/unit --cov=app --cov-report=xml
      
      - name: Run property tests
        run: pytest tests/properties -m property
      
      - name: Run integration tests
        run: pytest tests/integration -m integration
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
```
