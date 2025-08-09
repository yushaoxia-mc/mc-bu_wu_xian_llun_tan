import streamlit as st
import base64


    
from PIL import Image

def get_local_image_base64(path):
    with open(path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()


image_path = "牌子.png"  # 例如："my_bg.png"
image_base64 = get_local_image_base64(image_path)

# 2. 注入CSS样式，设置背景图片
st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpeg;base64,{image_base64}");
        background-size: cover;  /* 图片覆盖整个页面 */
        background-repeat: no-repeat;  /* 不重复显示图片 */
        background-attachment: fixed;  /* 图片固定,不随滚动条移动 */
        background-position: center;  /* 图片居中显示 */
    }}
    </style>
    """,
    unsafe_allow_html=True
)




image_path = "背景.png"  # 例如："my_bg.png"
image_base64 = get_local_image_base64(image_path)

# 2. 注入CSS样式，设置背景图片
st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpeg;base64,{image_base64}");
        background-size: cover;  /* 图片覆盖整个页面 */
        background-repeat: no-repeat;  /* 不重复显示图片 */
        background-attachment: fixed;  /* 图片固定,不随滚动条移动 */
        background-position: center;  /* 图片居中显示 */
    }}
    </style>
    """,
    unsafe_allow_html=True
)

def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# 替换为你的本地图片路径
image_path = "牌子.png"  # 例如："images/sidebar_background.png"

# 获取图片的Base64编码
base64_image = get_base64_image(image_path)

# 自定义CSS，使用Base64编码的图片作为侧边栏背景
st.markdown(
    f'''
    <style>
    [data-testid="stSidebar"] {{
        background-image: url("data:image/jpg;base64,{base64_image}");
        background-size: 375px 272px;
        background-position: top;
        background-repeat: no-repeat;
    }}
    
    /* 可选：调整侧边栏文字颜色以适应背景 */
    [data-testid="stSidebar"] .css-1d391kg {{
        color: white;  /* 如果背景较暗，将文字改为白色更易读 */
    }}
    </style>
    ''',
    unsafe_allow_html=True
)

page = st.sidebar.radio('主世界',['红石区','建筑区','模组区','告示牌','图片换色','神奇附魔书'])

def img_change(img):
    width,height = img.size
    img_array = img.load()
    for x in range(width):
        for y in range(height):
            r = img_array[x,y][0]
            g = img_array[x,y][1]
            b = img_array[x,y][2]
            img_array[x,y] = (b,g,r)
    return img



def page1():
    '''红石区'''
    st.title('红石黑科技')
    try:
        with open('背景音.mp3', 'rb') as audio_file:
            audio_bytes = audio_file.read()
        st.audio(audio_bytes, format='audio/mp3', start_time=0)
    except FileNotFoundError:
        st.error("找不到音频文件：背景音.mp3")
    except Exception as e:
        st.error(f"加载音频失败: {e}")

    st.write('原版生电基础机器："线"聚变：刷线机')
    
    try:
        st.image('刷线机.jpg', caption='刷线机设计图')
    except FileNotFoundError:
        st.error("找不到图片文件：刷线机.jpg")
    except Exception as e:
        st.error(f"加载图片失败: {e}")
    go = st.selectbox('点击跳转', ['bilibili'])
    if go == 'bilibili':
        st.link_button('点击跳转', 'https://www.bilibili.com/video/BV12e41157MH/?spm_id_from=333.1387.search.video_card.click')


    st.write('已经到基岩层了')
    
    

def page2():
    '''建筑区'''
    st.title(":city_sunrise:建筑区:circus_tent:")
    st.write('已经到基岩层了')

def page3():
    '''模组区'''
    st.title("模组区")
    st.write('已经到基岩层了')

def page4():
    '''告示牌'''
    st.title(":clipboard:告示牌:clipboard:")
    go = st.selectbox('你的支持是我最大的动力，去支持一下阿婆主吧！', ['我的bilibili'])
    if go == '我的bilibili':
        st.link_button('帮我一键三连', 'https://space.bilibili.com/3546671684257809?spm_id_from=333.337.0.0')
    with open('leave_messages.txt','r',encoding='utf-8')as f:
        m_l = f.read().split('\n')
    for i in range(len(m_l)):
        m_l[i]=m_l[i].split('#')
    for i in m_l:
        if i[1] == '陌生人':
            with st.chat_message('😁'):
                st.write(i[1],':',i[2])
        if i[1] == '好朋友':
            with st.chat_message('👌'):
                st.write(i[1],':',i[2])
    name = st.selectbox('我是...',['好朋友','陌生人'])
    n_m = st.text_input('我想说的话')
    if st.button('留言'):
        m_l.append([str(int(m_l[-1][0])+1),name,n_m])
    with open('leave_messages.txt','w',encoding='utf-8')as f:
        m = ''
        for i in m_l:
            m+=i[0] +'#' + i[1] + '#' + i[2]  + '\n'
        m = m[:-1]
        f.write(m)
    st.write('已经到基岩层了')


def page5():
    '''图片换色'''
    st.title('图片换色小游戏')
    u_f = st.file_uploader('上传图片',type=['png','jpg','jpeg'])
    if u_f:
        f_n = u_f.name
        f_t = u_f.type
        f_s = u_f.size
        img = Image.open(u_f)
        st.image(img)
        st.image(img_change(img))
def page6():
    '''神奇的附魔书'''
    st.title('真理附魔书')
    with open('我的世界词典.txt','r',encoding='utf-8')as f:
        w_l = f.read().split('\n')
    for i in range(len(w_l)):
        w_l[i] = w_l[i].split('#')
    w_d = {}
    for i in w_l:
        w_d[i[1]] = [int(i[0]),i[2]]
    with open('check_out_times.txt','r',encoding='utf-8') as f:
        t_l = f.read().split('\n')
    for i in range(len(t_l)):
        t_l[i] = t_l[i].split('#')
    t_d = {}
    for i in t_l:
        t_d[int(i[0])] = int(i[1])
    word = st.text_input('请输入你想查询的我的世界单词（首字母大写）')
    if word:
        if word in w_d:
            st.write(w_d[word])
        elif word == 'him':
                st.code('''I'VE ALWAYS BEEN HERE''')
        else:
            st.write('看来这是一本未完成的附魔书')





# 页面路由
if page == '红石区':
    page1()
elif page == '建筑区':
    page2()
elif page == '模组区':
    page3()
elif page == '告示牌':
    page4()
elif page == '图片换色':
    page5()
elif page == '神奇附魔书':
    page6()