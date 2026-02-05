import streamlit as st
import os
from pathlib import Path
from mutagen.mp3 import MP3
from mutagen.id3 import ID3
import io

st.set_page_config(page_title="Advanced MP3 Player", page_icon="🎵", layout="wide")

# Initialize session state for playlist
if 'playlist' not in st.session_state:
    st.session_state.playlist = []
if 'current_track' not in st.session_state:
    st.session_state.current_track = 0

def get_mp3_metadata(file_path):
    """Extract metadata from MP3 file"""
    try:
        audio = MP3(file_path)
        try:
            tags = ID3(file_path)
            title = tags.get('TIT2', Path(file_path).stem)
            artist = tags.get('TPE1', 'Unknown Artist')
            album = tags.get('TALB', 'Unknown Album')
        except:
            title = Path(file_path).stem
            artist = 'Unknown Artist'
            album = 'Unknown Album'
        
        duration = audio.info.length
        return {
            'title': str(title),
            'artist': str(artist),
            'album': str(album),
            'duration': duration
        }
    except:
        return None

# Main app
st.title("🎵 Advanced MP3 Streaming Player")

col1, col2 = st.columns([2, 1])

with col1:
    st.header("Now Playing")
    
    # File uploader with multiple files support
    uploaded_files = st.file_uploader(
        "Upload MP3 files", 
        type=['mp3'],
        accept_multiple_files=True
    )
    
    if uploaded_files:
        # Add to playlist
        if st.button("Add to Playlist"):
            for file in uploaded_files:
                if file not in st.session_state.playlist:
                    st.session_state.playlist.append(file)
            st.success(f"Added {len(uploaded_files)} file(s) to playlist")
    
    # Display current track
    if st.session_state.playlist:
        current_file = st.session_state.playlist[st.session_state.current_track]
        
        st.subheader(f"🎵 {current_file.name}")
        st.audio(current_file, format='audio/mp3')
        
        # Playback controls
        col_prev, col_next, col_clear = st.columns([1, 1, 1])
        
        with col_prev:
            if st.button("⏮️ Previous"):
                if st.session_state.current_track > 0:
                    st.session_state.current_track -= 1
                    st.rerun()
        
        with col_next:
            if st.button("⏭️ Next"):
                if st.session_state.current_track < len(st.session_state.playlist) - 1:
                    st.session_state.current_track += 1
                    st.rerun()
        
        with col_clear:
            if st.button("🗑️ Clear Playlist"):
                st.session_state.playlist = []
                st.session_state.current_track = 0
                st.rerun()

with col2:
    st.header("Playlist")
    
    if st.session_state.playlist:
        st.info(f"📊 Total tracks: {len(st.session_state.playlist)}")
        
        for idx, file in enumerate(st.session_state.playlist):
            is_current = idx == st.session_state.current_track
            prefix = "▶️" if is_current else "🎵"
            
            if st.button(f"{prefix} {file.name}", key=f"track_{idx}"):
                st.session_state.current_track = idx
                st.rerun()
    else:
        st.info("Playlist is empty. Upload some MP3 files!")

# Sidebar
st.sidebar.header("📁 Local Library")
music_dir = st.sidebar.text_input("Music directory:", value="./music")

if st.sidebar.button("Load from Directory"):
    if os.path.exists(music_dir):
        mp3_files = list(Path(music_dir).glob("*.mp3"))
        st.sidebar.success(f"Found {len(mp3_files)} files")
        
        for mp3_file in mp3_files:
            with open(mp3_file, 'rb') as f:
                # This is a workaround - in a real app you'd handle this differently
                st.sidebar.write(f"📄 {mp3_file.name}")
    else:
        st.sidebar.error("Directory not found")

