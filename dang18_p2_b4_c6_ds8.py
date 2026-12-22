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




def bt_dang18_p2_b4_c6_ds8(self):
    # Dạng 18: Bài toán chuyển động – Ô tô đi từ Hà Nội đến Cửa Lò (Bài 6.44 SGK)
    def fmt_mixed(r):
        if r.q == 1:
            return str(r.p)
        ip = int(r.p // r.q)
        rem = int(r.p % r.q)
        if ip == 0:
            return '\\frac{%s}{%s}' % (rem, r.q)
        return '%s\\frac{%s}{%s}' % (ip, rem, r.q)

    valid_cases = []
    for v1 in [45, 48, 50, 60, 72]:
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
                    if s2 <= 0:
                        continue
                    v2_on = Rational(s2, t_du_kien - t_tong_dau)
                    if v2_on.q != 1:
                        continue
                    x_vd = int(v2_on) - v1
                    if x_vd <= 0:
                        continue
                    valid_cases.append((v1, t_du_kien, t_tong_dau, nghi_phut, t_nghi, t1, int(s1), s2, s_tong, x_vd))

    v1, t_du_kien, t_tong_dau, nghi_phut, t_nghi, t1, s1, s2, s_tong, x_vd = random.choice(valid_cases)
    x_vdc = x_vd + random.choice([5, 10, 15])
    p_vdc = t_tong_dau + Rational(s2, v1 + x_vdc)
    early_vdc = t_du_kien - p_vdc
    early_wrong = early_vdc + Rational(1, 5)

    t1_tex = fmt_mixed(t1)
    t_nghi_tex = '\\frac{%s}{%s}' % (t_nghi.p, t_nghi.q)
    p_vdc_tex = fmt_mixed(p_vdc)
    early_tex = fmt_mixed(early_vdc)
    early_wrong_tex = fmt_mixed(early_wrong)

    nb_da_1_d = '\\True Độ dài quãng đường Hà Nội – Cửa Lò là $%s\\text{ km}$ và quãng đường còn lại sau khi dừng nghỉ là $%s\\text{ km}$' % (s_tong, s2)
    nb_da_1_s = 'Độ dài quãng đường Hà Nội – Cửa Lò là $%s\\text{ km}$ và quãng đường còn lại sau khi dừng nghỉ là $%s\\text{ km}$' % (s_tong, s1)
    loigiai_nb_1 = ('Quãng đường Hà Nội – Cửa Lò dài $%s \\cdot %s = %s\\text{ (km)}$. Chặng đầu xe đi được $%s \\cdot %s = %s\\text{ (km)}$, nên quãng đường còn lại là $%s - %s = %s\\text{ (km)}$.'
                    % (v1, t_du_kien, s_tong, v1, t1_tex, s1, s_tong, s1, s2))

    th_da_1_d = '\\True Biểu thức $P$ biểu thị tổng thời gian thực tế (tính bằng giờ) xe chạy hết quãng đường (kể cả thời gian nghỉ) là $P = %s + \\frac{%s}{%s + x}$' % (t_tong_dau, s2, v1)
    th_da_1_s = 'Biểu thức $P$ biểu thị tổng thời gian thực tế (tính bằng giờ) xe chạy hết quãng đường (kể cả thời gian nghỉ) là $P = %s + \\frac{%s}{%s + x}$' % (t1_tex, s2, v1)
    loigiai_th_1 = ('Thời gian chặng đầu và thời gian nghỉ $%s$ phút ($%s$ giờ) là $%s + %s = %s$ (giờ). Thời gian đi chặng hai là $\\frac{%s}{%s + x}$ (giờ). Vậy $P = %s + \\frac{%s}{%s + x}$.'
                    % (nghi_phut, t_nghi_tex, t1_tex, t_nghi_tex, t_tong_dau, s2, v1, t_tong_dau, s2, v1))

    vd_da_1_d = '\\True Nếu tăng vận tốc thêm $%s\\text{ km/h}$ ở chặng thứ hai thì xe đến Cửa Lò đúng thời gian dự kiến là $%s\\text{ giờ}$' % (x_vd, t_du_kien)
    vd_da_1_s = 'Nếu tăng vận tốc thêm $%s\\text{ km/h}$ ở chặng thứ hai thì xe đến Cửa Lò muộn hơn dự kiến $1\\text{ giờ}$' % x_vd
    loigiai_vd_1 = ('Thay $x = %s$ vào $P$, ta được $P = %s + \\frac{%s}{%s + %s} = %s + %s = %s$ (giờ), đúng bằng thời gian dự kiến.'
                    % (x_vd, t_tong_dau, s2, v1, x_vd, t_tong_dau, t_du_kien - t_tong_dau, t_du_kien))

    vdc_da_1_d = '\\True Nếu tăng vận tốc thêm $%s\\text{ km/h}$ ở chặng thứ hai thì xe đến Cửa Lò sớm hơn dự kiến $%s\\text{ giờ}$' % (x_vdc, early_tex)
    vdc_da_1_s = 'Nếu tăng vận tốc thêm $%s\\text{ km/h}$ ở chặng thứ hai thì xe đến Cửa Lò sớm hơn dự kiến $%s\\text{ giờ}$' % (x_vdc, early_wrong_tex)
    loigiai_vdc_1 = ('Thay $x = %s$ vào $P$, ta được $P = %s + \\frac{%s}{%s} = %s$ (giờ), sớm hơn dự kiến $%s - %s = %s$ (giờ).'
                     % (x_vdc, t_tong_dau, s2, v1 + x_vdc, p_vdc_tex, t_du_kien, p_vdc_tex, early_tex))

    while True:
        nb_da_1 = random.choice([nb_da_1_d, nb_da_1_s])
        th_da_1 = random.choice([th_da_1_d, th_da_1_s])
        vd_da_1 = random.choice([vd_da_1_d, vd_da_1_s])
        vdc_da_1 = random.choice([vdc_da_1_d, vdc_da_1_s])
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= sum('\\True' in ans for ans in answers) <= 3:
            break

    combined = list(zip(answers, [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    noidungcauhoi = ('Một xe ô tô đi từ Hà Nội đến Cửa Lò với vận tốc $%s\\text{ km/h}$ và dự kiến đến Cửa Lò sau $%s\\text{ giờ}$ xe chạy. Tuy nhiên, sau $%s\\text{ giờ}$ chạy với vận tốc $%s\\text{ km/h}$, xe dừng nghỉ $%s\\text{ phút}$. Sau khi dừng nghỉ, xe tăng vận tốc thêm $x\\text{ (km/h)}$ ($x > 0$) ở chặng thứ hai. Xét tính đúng sai của các khẳng định sau:'
                     % (v1, t_du_kien, t1_tex, v1, nghi_phut))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers[0]) + '}\n' +
               '{' + str(shuffled_answers[1]) + '}\n' +
               '{' + str(shuffled_answers[2]) + '}\n' +
               '{' + str(shuffled_answers[3]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions[0]) + '\n' +
               '\\item ' + str(shuffled_solutions[1]) + '\n' +
               '\\item ' + str(shuffled_solutions[2]) + '\n' +
               '\\item ' + str(shuffled_solutions[3]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
