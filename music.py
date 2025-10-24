import streamlit as st

st.title('🎵简易音乐播放器')
st.text('网易云音乐推荐，支持切歌和基本播放控制')

images=[
    {
      'photo':'https://p2.music.126.net/kVwk6b8Qdya8oDyGDcyAVA==/1364493930777368.jpg?param=210y210',
      'parm':'专辑封面',  
      'name':'于是🎧️',
      'author':'歌手:邓紫棋',
      'time':'时长:3:49',
      'url':'https://music.163.com/song/media/outer/url?id=36198060.mp3'
    },
    {
      'photo':'https://p1.music.126.net/Ym3N-yC83r8l0Sf6ht5qIA==/109951165454950112.jpg?param=210y210',
      'parm':'专辑封面',  
      'name':'My love🎧️',
      'author':'歌手:颜人中',
      'time':'时长:3:14',
      'url':'https://music.163.com/song/media/outer/url?id=1493976789.mp3'
    },
    {
      'photo':'https://p2.music.126.net/Ws93IUrJGR_lK-QEsdKTWw==/109951168408373477.jpg?param=210y210',
      'parm':'专辑封面',  
      'name':'遐想🎧️',
      'author':'歌手:郑润泽',
      'time':'时长:3:09',
      'url':'https://music.163.com/song/media/outer/url?id=2018733994.mp3'
    },
    ]


if 'ind' not in st.session_state:
   st.session_state['ind']= 0

def nextImg ():
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)
def nextWmg ():
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)


a1, a2 = st.columns([1,2])
with a1:
    st.image(images[st.session_state['ind']]['photo'],caption=images[st.session_state['ind']]['parm'])

with a2:
    st.header(images[st.session_state['ind']]['name'])
    st.subheader(images[st.session_state['ind']]['author'])
    st.subheader(images[st.session_state['ind']]['time'])
    c1,c2=st.columns(2)
    with c1:
         st.button('⏮︎上一首',on_click=nextImg,use_container_width=True)
    with c2:
         st.button('下一首⏭︎',on_click=nextWmg,use_container_width=True)

st.audio(images[st.session_state['ind']]['url'])




