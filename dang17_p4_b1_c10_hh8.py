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


def bt_dang17_p4_b1_c10_hh8(self):
    # Dạng 17: Ứng dụng thực tế - Sản xuất hộp quà tam giác đều
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        a = random.choice([12, 16, 20, 24])
        d = random.randint(a + 2, a + 8)
        so_hop = random.choice([200, 400, 500, 800, 1000])
        nua_a = a // 2
        p = (3 * a) // 2
        sxq = p * d
        # S_day = nua_a^2 * sqrt(3)
        he_so_s_day = nua_a**2
        s_day_val = (Decimal(str(he_so_s_day)) * Decimal('1.73')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        s_tp_1_hop = Decimal(str(sxq)) + s_day_val
        tong_cm2 = s_tp_1_hop * Decimal(str(so_hop))
        tong_m2 = (tong_cm2 / Decimal('10000')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        s_day_str = str(s_day_val).replace('.', ',')
        s_tp_1_str = str(s_tp_1_hop).replace('.', ',')
        tong_cm2_str = str(tong_cm2).replace('.', ',')
        tong_m2_str = str(tong_m2).replace('.', ',')

        hinh_ve = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (2,-1.5);
\\coordinate (C) at (5,0);
\\coordinate (H) at ($(A)!0.5!(B)$);
\\coordinate (M) at ($(B)!0.5!(C)$);
\\coordinate (O) at (intersection of C--H and A--M);
\\coordinate (S) at ($(O)+(0,3.8)$);
\\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(H);
\\draw[line width=1pt, dashed] (A)--(C) (C)--(H) (A)--(M) (S)--(O) (O)--(H);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (H) circle (1pt) node[below left] {$H$};
\\fill (O) circle (1pt) node[below] {$O$};
\\end{tikzpicture}
\\end{center}'''

        noidungcauhoi = ('''Một cơ sở sản xuất hộp quà lưu niệm thiết kế mẫu hộp có dạng hình chóp tam giác đều $S.ABC$ bằng bìa cứng. Đáy hộp là tam giác đều cạnh $%s\\text{ cm}$, trung đoạn của hộp dài $%s\\text{ cm}$. Nếu cơ sở đó sản xuất $%s$ chiếc hộp hoàn chỉnh (bao gồm cả mặt đáy và $3$ mặt bên), hãy tính tổng diện tích bìa cứng tối thiểu cần sử dụng theo đơn vị mét vuông ($\\text{m}^2$), lấy $\\sqrt{3} \\approx 1,73$, làm tròn kết quả cuối cùng đến chữ số thập phân thứ hai và bỏ qua các mép dán.\\\\
%s''' % (a, d, so_hop, hinh_ve))

        loigiai = ('''Nửa chu vi mặt đáy của mỗi chiếc hộp quà là:\\\\
$p = \\frac{3 \\cdot %s}{2} = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của mỗi chiếc hộp quà là:\\\\
$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Gọi $H$ là trung điểm của cạnh đáy $AB$. Chiều cao $CH$ của tam giác đều $ABC$ là:\\\\
$CH = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = %s\\sqrt{3}\\text{ (cm)}$.\\\\
Diện tích mặt đáy của mỗi chiếc hộp quà là:\\\\
$S_{đáy} = \\frac{1}{2} \\cdot %s \\cdot %s\\sqrt{3} = %s\\sqrt{3} \\approx %s \\cdot 1,73 = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích bìa cứng làm $1$ chiếc hộp hoàn chỉnh (diện tích toàn phần) là:\\\\
$S_{tp} = S_{xq} + S_{đáy} \\approx %s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Tổng diện tích bìa cứng tối thiểu cần sử dụng để sản xuất $%s$ chiếc hộp là:\\\\
$S_{tổng} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)} \\approx %s\\text{ (m}^2\\text{)}$.''' % (
            a, p,
            p, d, sxq,
            a, nua_a, a**2, nua_a**2, nua_a,
            a, nua_a, he_so_s_day, he_so_s_day, s_day_str,
            sxq, s_day_str, s_tp_1_str,
            so_hop,
            so_hop, s_tp_1_str, tong_cm2_str, tong_m2_str
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
