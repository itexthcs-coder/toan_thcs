import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D




def bt_dang18_p4_b4_c6_ds8(self):
    # Dạng 18: Bài toán chuyển động đường bộ – Ô tô dừng nghỉ và tăng tốc (Bài 6.44 SGK)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        def fmt_mixed(r):
            if r.q == 1:
                return str(r.p)
            ip = int(r.p // r.q)
            rem = int(r.p % r.q)
            if ip == 0:
                return '\\frac{%s}{%s}' % (rem, r.q)
            return '%s\\frac{%s}{%s}' % (ip, rem, r.q)

        valid_cases = []
        for v1 in [45, 48, 50, 60]:
            for t_du_kien in [4, 5, 6]:
                for t_tong_dau in [2, 3]:
                    if t_du_kien <= t_tong_dau:
                        continue
                    for nghi_phut in [15, 20, 30]:
                        t_nghi = Rational(nghi_phut, 60)
                        t1 = t_tong_dau - t_nghi
                        s1 = v1 * t1
                        if s1.q != 1:
                            continue
                        s_tong = v1 * t_du_kien
                        s2 = s_tong - int(s1)
                        good_xs = []
                        for xv in [5, 10, 15, 20, 25, 30]:
                            T_val = t_tong_dau + Rational(s2, v1 + xv)
                            if (abs(t_du_kien - T_val) * 60).q == 1:
                                good_xs.append(xv)
                        if len(good_xs) >= 2:
                            valid_cases.append((v1, t_du_kien, t_tong_dau, nghi_phut, t_nghi, t1, int(s1), s2, s_tong, good_xs))

        v1, t_du_kien, t_tong_dau, nghi_phut, t_nghi, t1, s1, s2, s_tong, good_xs = random.choice(valid_cases)
        x1, x2 = sorted(random.sample(good_xs, 2))
        t1_tex = fmt_mixed(t1)
        t_nghi_tex = '\\frac{%s}{%s}' % (t_nghi.p, t_nghi.q)

        def eval_case(xv):
            t2_frac = Rational(s2, v1 + xv)
            T_val = t_tong_dau + t2_frac
            t2_tex = fmt_mixed(t2_frac)
            T_tex = fmt_mixed(T_val)
            diff = t_du_kien - T_val
            if diff > 0:
                mins = int(diff * 60)
                cmp_txt = 'Vì $%s < %s$ nên xe đến B sớm hơn dự kiến $%s - %s = %s\\text{ giờ} = %s\\text{ phút}$.' % (T_tex, t_du_kien, t_du_kien, T_tex, fmt_mixed(diff), mins)
            elif diff == 0:
                cmp_txt = 'Vì $%s = %s$ nên xe đến B đúng giờ dự kiến.' % (T_tex, t_du_kien)
            else:
                late = -diff
                mins = int(late * 60)
                cmp_txt = 'Vì $%s > %s$ nên xe đến B muộn hơn dự kiến $%s - %s = %s\\text{ giờ} = %s\\text{ phút}$.' % (T_tex, t_du_kien, T_tex, t_du_kien, fmt_mixed(late), mins)
            return '- Tại $x = %s$: $T = %s + \\frac{%s}{%s + %s} = %s + %s = %s\\text{ (giờ)}$. %s' % (xv, t_tong_dau, s2, v1, xv, t_tong_dau, t2_tex, T_tex, cmp_txt)

        noidungcauhoi = ('Một xe khách đi từ Thành phố A đến Thành phố B với vận tốc $%s\\text{ km/h}$ và dự kiến đến B sau $%s\\text{ giờ}$ chạy. Tuy nhiên, sau khi đi được $%s\\text{ giờ}$ với vận tốc $%s\\text{ km/h}$, xe dừng nghỉ $%s\\text{ phút}$. Sau khi nghỉ, để đảm bảo hành trình, tài xế tăng vận tốc thêm $x\\text{ (km/h)}$ ($x > 0$) ở chặng thứ hai. \\\\\n'
                         'a) Tính độ dài quãng đường AB và quãng đường còn lại sau khi xe dừng nghỉ. \\\\\n'
                         'b) Viết biểu thức $T$ theo biến $x$ biểu thị tổng thời gian thực tế (tính bằng giờ) xe đi hết quãng đường AB (kể cả thời gian nghỉ). \\\\\n'
                         'c) Tính giá trị của $T$ tại $x = %s$ và $x = %s$; cho biết trong mỗi trường hợp xe đến B đúng giờ, sớm hơn hay muộn hơn dự kiến bao nhiêu phút.'
                         % (v1, t_du_kien, t1_tex, v1, nghi_phut, x1, x2))

        loigiai = ('\\begin{enumEX}[a)]{1} \n'
                   '\\item Độ dài quãng đường AB là $%s \\cdot %s = %s\\text{ (km)}$.\\\\\n'
                   'Quãng đường xe đi được trong chặng đầu là $%s \\cdot %s = %s\\text{ (km)}$, nên quãng đường còn lại sau khi dừng nghỉ là $%s - %s = %s\\text{ (km)}$. \n'
                   '\\item Đổi $%s\\text{ phút} = %s\\text{ giờ}$. Tổng thời gian xe chạy ở chặng đầu và thời gian dừng nghỉ là $%s + %s = %s\\text{ (giờ)}$.\\\\\n'
                   'Vận tốc của xe ở chặng thứ hai là $%s + x\\text{ (km/h)}$, nên thời gian xe đi hết quãng đường còn lại là $\\frac{%s}{%s + x}\\text{ (giờ)}$.\\\\\n'
                   'Vậy biểu thức biểu thị tổng thời gian thực tế xe đi hết quãng đường AB là:\\\\\n'
                   '$$T = %s + \\frac{%s}{%s + x}\\text{ (giờ)}.$$ \n'
                   '\\item %s\\\\\n'
                   '%s \n'
                   '\\end{enumEX} \n'
                   % (v1, t_du_kien, s_tong, v1, t1_tex, s1, s_tong, s1, s2,
                      nghi_phut, t_nghi_tex, t1_tex, t_nghi_tex, t_tong_dau,
                      v1, s2, v1, t_tong_dau, s2, v1,
                      eval_case(x1), eval_case(x2)))
        
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' + str(noidungcauhoi) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
