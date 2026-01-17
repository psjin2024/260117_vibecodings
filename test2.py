import tkinter as tk
from datetime import datetime
import time

class DesktopClock:
    def __init__(self):
        self.root = tk.Tk()
        
        # 제목 표시줄 제거
        self.root.overrideredirect(True)
        
        # 창을 항상 위에 표시
        self.root.attributes('-topmost', True)
        
        # 투명도 설정 및 변수 초기화
        self.alpha = 0.95
        self.root.attributes('-alpha', self.alpha)
        
        # 창 크기 설정 (날짜 및 투명도 슬라이더를 위해 높이 증가)
        window_width = 450
        window_height = 240
        
        # 화면 중앙에 배치하기 위한 계산
        self.root.update_idletasks()  # 창 정보를 업데이트
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # 중앙 좌표 계산
        center_x = (screen_width - window_width) // 2
        center_y = (screen_height - window_height) // 2
        
        # 창 크기와 위치 설정 (화면 중앙)
        self.root.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")
        
        # 배경색 설정 (가독성 높은 어두운 색상)
        self.bg_color = '#1a1a2e'  # 진한 남색 배경
        self.root.configure(bg=self.bg_color)
        
        # 한글 폰트 설정 (Windows에서 잘 보이는 폰트)
        try:
            # 맑은 고딕 시도
            time_font = ('맑은 고딕', 42, 'bold')
            date_font = ('맑은 고딕', 16)
            alpha_font = ('맑은 고딕', 10)
        except:
            try:
                # 나눔고딕 시도
                time_font = ('NanumGothic', 42, 'bold')
                date_font = ('NanumGothic', 16)
                alpha_font = ('NanumGothic', 10)
            except:
                # 기본 폰트 사용
                time_font = ('Arial', 42, 'bold')
                date_font = ('Arial', 16)
                alpha_font = ('Arial', 10)
        
        # 시간 표시 레이블 (가운데 정렬)
        self.time_label = tk.Label(
            self.root,
            font=time_font,
            fg='#00d9ff',  # 밝은 청록색 (가독성 높음)
            bg=self.bg_color,
            anchor='center',
            padx=20,
            pady=10
        )
        self.time_label.pack(expand=True, fill='both')
        
        # 날짜 표시 레이블
        self.date_label = tk.Label(
            self.root,
            font=date_font,
            fg='#a0e7ff',  # 밝은 하늘색
            bg=self.bg_color,
            anchor='center',
            padx=20,
            pady=5
        )
        self.date_label.pack(expand=True, fill='both')
        
        # 투명도 조절 슬라이더 프레임
        self.alpha_frame = tk.Frame(self.root, bg=self.bg_color)
        self.alpha_frame.pack(fill='x', side='bottom', padx=20, pady=5)
        
        # 투명도 표시 레이블
        self.alpha_label = tk.Label(
            self.alpha_frame,
            font=alpha_font,
            fg='#888888',  # 회색
            bg=self.bg_color,
            anchor='center',
            pady=2
        )
        self.alpha_label.pack()
        
        # 투명도 조절 슬라이더 (30% ~ 100%) - 하나의 버튼만 표시되도록 설정
        # command는 값이 변경될 때마다 자동 호출됨 (드래그 중에도 작동)
        self.alpha_scale = tk.Scale(
            self.alpha_frame,
            from_=30,
            to=100,
            orient=tk.HORIZONTAL,
            length=400,
            resolution=1,  # 1단위로 조정
            bg=self.bg_color,
            fg='#00d9ff',
            troughcolor='#2a2a3e',
            activebackground='#00d9ff',
            highlightthickness=0,
            borderwidth=0,
            sliderrelief='raised',  # 슬라이더 버튼 스타일
            sliderlength=25,  # 슬라이더 버튼 길이 (하나만 보이도록)
            showvalue=0,  # 값 표시 안 함
            command=self.on_alpha_scale_change,  # 이 콜백이 드래그 중에도 자동 호출됨
            tickinterval=0  # 눈금 표시 안 함
        )
        self.alpha_scale.set(int(self.alpha * 100))  # 초기값 설정
        self.alpha_scale.pack(pady=2)
        
        # 슬라이더가 드래그 가능하도록 명시적으로 설정
        self.alpha_scale.configure(state='normal')
        
        # 슬라이더 드래그 중 실시간 업데이트 함수 (즉시 실행)
        def on_slider_drag(event):
            # 드래그 중 즉시 투명도 업데이트
            try:
                # 슬라이더의 현재 값을 즉시 가져와서 업데이트
                current_value = self.alpha_scale.get()
                # 즉시 업데이트 (지연 없이)
                new_alpha = float(current_value) / 100.0
                # 항상 업데이트 (드래그 중 부드러운 반응을 위해)
                self.alpha = new_alpha
                self.root.attributes('-alpha', self.alpha)
                # 레이블 업데이트
                alpha_percent = int(self.alpha * 100)
                self.alpha_label.config(text=f"투명도: {alpha_percent}%")
            except Exception as e:
                # 에러 발생 시 command 콜백에 의존
                pass
            # return 하지 않음 - Scale 위젯의 기본 동작 유지
        
        # 슬라이더 영역에서 창 이동 완전 차단
        def stop_window_move(event):
            return 'break'
        
        # 프레임과 레이블에서 창 이동 차단
        self.alpha_frame.bind('<Button-1>', stop_window_move)
        self.alpha_frame.bind('<B1-Motion>', stop_window_move)
        self.alpha_frame.bind('<ButtonPress-1>', stop_window_move)
        self.alpha_label.bind('<Button-1>', stop_window_move)
        self.alpha_label.bind('<B1-Motion>', stop_window_move)
        self.alpha_label.bind('<ButtonPress-1>', stop_window_move)
        
        # 슬라이더 자체에 드래그 이벤트 바인딩 (드래그 중 실시간 업데이트)
        # '+' 없이 바인딩하여 확실하게 실행 (기존 핸들러와 함께 실행)
        self.alpha_scale.bind('<B1-Motion>', on_slider_drag)
        self.alpha_scale.bind('<Button1-Motion>', on_slider_drag)
        self.alpha_scale.bind('<Motion>', lambda e: None)  # 일반 마우스 이동은 무시
        # Button-1은 슬라이더가 자동으로 처리하도록 함
        
        # 슬라이더의 모든 내부 위젯에도 이벤트 바인딩 (더 확실하게)
        def bind_slider_children(widget, depth=0):
            if depth > 10:  # 무한 재귀 방지
                return
            try:
                for child in widget.winfo_children():
                    # 슬라이더 thumb(버튼)에서 드래그 시 실시간 업데이트
                    child.bind('<B1-Motion>', on_slider_drag)
                    child.bind('<Button1-Motion>', on_slider_drag)
                    # Button-1은 슬라이더가 자동으로 처리하도록 함
                    bind_slider_children(child, depth + 1)  # 재귀적으로 모든 자식에 적용
            except:
                pass
        
        # 슬라이더가 완전히 렌더링된 후에 여러 번 바인딩 (더 확실하게)
        def setup_slider_events():
            bind_slider_children(self.alpha_scale)
            # 한 번 더 시도 (렌더링 지연 고려)
            self.root.after(100, lambda: bind_slider_children(self.alpha_scale))
        
        self.root.after(10, setup_slider_events)
        
        self.update_alpha_display()  # 초기 투명도 표시
        
        # 시간 업데이트
        self.update_time()
        
        # 창 이동 가능하게 설정 (드래그)
        self.root.bind('<Button-1>', self.start_move)
        self.root.bind('<B1-Motion>', self.on_move)
        self.root.bind('<ButtonRelease-1>', self.stop_move)
        self.start_x = 0
        self.start_y = 0
        self.is_moving = False
        
        # 투명도 조절 단축키 설정
        self.root.bind('<Up>', self.increase_alpha)
        self.root.bind('<Down>', self.decrease_alpha)
        self.root.bind('<plus>', self.increase_alpha)
        self.root.bind('<minus>', self.decrease_alpha)
        self.root.bind('<equal>', self.increase_alpha)  # + 키 (Shift 없이)
        
        # 창 닫기 단축키 설정 (여러 방식으로 바인딩)
        self.root.bind('<Escape>', lambda e: self.close_window())
        self.root.bind('<KeyPress-Escape>', lambda e: self.close_window())
        self.root.bind('<q>', lambda e: self.close_window())
        
        # 모든 위젯에 ESC 키 바인딩
        def bind_escape(widget):
            widget.bind('<Escape>', lambda e: self.close_window())
            widget.bind('<KeyPress-Escape>', lambda e: self.close_window())
            for child in widget.winfo_children():
                bind_escape(child)
        
        bind_escape(self.root)
        
        # 키보드 입력을 받을 수 있도록 포커스 설정
        self.root.focus_force()
        self.root.focus_set()
        
    def is_slider_area(self, widget):
        """위젯이 슬라이더 영역인지 확인"""
        try:
            # 직접 비교
            if widget == self.alpha_scale or widget == self.alpha_frame or widget == self.alpha_label:
                return True
            
            # 위젯 이름으로 확인
            widget_name = str(widget)
            if 'alpha' in widget_name.lower() or 'scale' in widget_name.lower():
                return True
            
            # 부모 위젯 체크 (더 깊이 확인)
            current = widget
            for _ in range(15):  # 최대 15단계까지 부모 확인
                if current == self.alpha_scale or current == self.alpha_frame or current == self.alpha_label:
                    return True
                if hasattr(current, 'master') and current.master:
                    current = current.master
                else:
                    break
        except:
            pass
        return False
    
    def start_move(self, event):
        # 슬라이더 영역에서는 창 이동하지 않음
        if self.is_slider_area(event.widget):
            return
        
        # 좌표로도 확인 (슬라이더 프레임 영역 체크)
        try:
            # 슬라이더 프레임의 창 내부 좌표
            frame_x = self.alpha_frame.winfo_x()
            frame_y = self.alpha_frame.winfo_y()
            frame_width = self.alpha_frame.winfo_width()
            frame_height = self.alpha_frame.winfo_height()
            
            # 이벤트 좌표가 슬라이더 프레임 영역 내에 있는지 확인
            if frame_width > 0 and frame_height > 0:  # 프레임이 초기화된 후에만
                if (frame_x <= event.x <= frame_x + frame_width and
                    frame_y <= event.y <= frame_y + frame_height):
                    return
        except:
            pass
        
        self.start_x = event.x
        self.start_y = event.y
        self.is_moving = True
        
    def on_move(self, event):
        # 슬라이더 영역에서는 창 이동하지 않음
        if self.is_slider_area(event.widget):
            return
        
        # 이동 중이 아니면 리턴
        if not hasattr(self, 'is_moving') or not self.is_moving:
            return
        
        x = self.root.winfo_x() + event.x - self.start_x
        y = self.root.winfo_y() + event.y - self.start_y
        self.root.geometry(f"+{x}+{y}")
    
    def stop_move(self, event):
        """마우스 버튼을 놓을 때"""
        self.is_moving = False
    
    def increase_alpha(self, event=None):
        """투명도 증가 (더 불투명하게)"""
        self.alpha = min(1.0, self.alpha + 0.05)
        self.root.attributes('-alpha', self.alpha)
        self.update_alpha_display()
    
    def decrease_alpha(self, event=None):
        """투명도 감소 (더 투명하게)"""
        self.alpha = max(0.3, self.alpha - 0.05)
        self.root.attributes('-alpha', self.alpha)
        self.update_alpha_display()
    
    def on_alpha_scale_change(self, value=None):
        """슬라이더 값 변경 시 호출 (드래그 중 실시간 반영)"""
        try:
            # value가 None이면 슬라이더에서 직접 값을 가져옴
            if value is None:
                value = self.alpha_scale.get()
            else:
                # value가 문자열일 수 있으므로 변환
                try:
                    value = float(value)
                except:
                    value = self.alpha_scale.get()
            
            new_alpha = float(value) / 100.0
            # 값이 변경되었을 때만 업데이트 (성능 최적화)
            if abs(new_alpha - self.alpha) > 0.001 or True:  # 드래그 중에는 항상 업데이트
                self.alpha = new_alpha
                self.root.attributes('-alpha', self.alpha)
                # 레이블 업데이트
                alpha_percent = int(self.alpha * 100)
                self.alpha_label.config(text=f"투명도: {alpha_percent}%")
        except Exception as e:
            # 에러 발생 시에도 슬라이더에서 직접 값을 가져와서 시도
            try:
                value = self.alpha_scale.get()
                new_alpha = float(value) / 100.0
                self.alpha = new_alpha
                self.root.attributes('-alpha', self.alpha)
                alpha_percent = int(self.alpha * 100)
                self.alpha_label.config(text=f"투명도: {alpha_percent}%")
            except:
                pass
    
    def update_alpha_display(self):
        """투명도 표시 업데이트"""
        alpha_percent = int(self.alpha * 100)
        self.alpha_label.config(text=f"투명도: {alpha_percent}%")
        # 슬라이더 값도 업데이트 (키보드 단축키 사용 시, 무한 루프 방지)
        current_scale_value = self.alpha_scale.get()
        if abs(current_scale_value - alpha_percent) > 1:  # 1% 이상 차이날 때만 업데이트
            self.alpha_scale.set(alpha_percent)
    
    def close_window(self):
        """창 닫기"""
        self.root.destroy()
        
    def update_time(self):
        # 현재 시간 가져오기
        now = datetime.now()
        
        # 시간 형식: HH:MM:SS (가운데 정렬)
        time_str = now.strftime("%H:%M:%S")
        self.time_label.config(text=time_str)
        
        # 날짜 형식: YYYY년 MM월 DD일 요일
        date_str = now.strftime("%Y년 %m월 %d일 %A")
        # 요일을 한글로 변환
        weekday_map = {
            'Monday': '월요일',
            'Tuesday': '화요일',
            'Wednesday': '수요일',
            'Thursday': '목요일',
            'Friday': '금요일',
            'Saturday': '토요일',
            'Sunday': '일요일'
        }
        for eng, kor in weekday_map.items():
            date_str = date_str.replace(eng, kor)
        self.date_label.config(text=date_str)
        
        # 1초 후 다시 업데이트
        self.root.after(1000, self.update_time)
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    clock = DesktopClock()
    clock.run()
