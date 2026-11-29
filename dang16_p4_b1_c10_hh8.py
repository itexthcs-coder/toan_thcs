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


def bt_dang16_p4_b1_c10_hh8(self):
    # Dạng 16: Ứng dụng thực tế - Thiết kế lều trại dã ngoại
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        # Chọn các số thập phân đẹp tạo bộ Pythagore: ví dụ (1.5, 2.0, 2.5) -> a=3, b=2.5, d=2
        bo_so = [
            (Decimal('3'), Decimal('2.5'), Decimal('1.5'), Decimal('2')),
            (Decimal('2.4'), Decimal('2'), Decimal('1.2'), Decimal('1.6')),
            (Decimal('3.6'), Decimal('3'), Decimal('1.8'), Decimal('2.4')),
            (Decimal('4.8'), Decimal('4'), Decimal('2.4'), Decimal('3.2')),
            (Decimal('2'), Decimal('2.6'), Decimal('1'), Decimal('2.4'))
        ]
        a, b, nua_a, d = random.choice(bo_so)
        hao_hut = random.choice([4, 5, 6, 8, 10])
        p = (Decimal('3') * a) / Decimal('2')
        sxq = p * d
        he_so_tong = Decimal('1') + Decimal(str(hao_hut)) / Decimal('100')
        s_vai = (sxq * he_so_tong).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        a_str = str(a).replace('.', ',')
        b_str = str(b).replace('.', ',')
        nua_a_str = str(nua_a).replace('.', ',')
        d_str = str(d).replace('.', ',')
        p_str = str(p).replace('.', ',')
        sxq_str = str(sxq).replace('.', ',')
        s_vai_str = str(s_vai).replace('.', ',')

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

        noidungcauhoi = ('''Một chiếc lều dã ngoại có dạng hình chóp tam giác đều $S.ABC$ với độ dài cạnh đáy bằng $%s\\text{ m}$ và độ dài cạnh bên bằng $%s\\text{ m}$. Người ta cần may vải bạt để phủ kín $3$ mặt bên của lều (không tính mặt đáy). Tính diện tích vải bạt cần dùng (làm tròn kết quả đến chữ số thập phân thứ hai), biết rằng phần vải hao hụt do đường may chiếm $%s\\%%$ tổng diện tích các mặt bên.\\\\
%s''' % (a_str, b_str, hao_hut, hinh_ve))

        loigiai = ('''Mô hình hóa chiếc lều dã ngoại bằng hình chóp tam giác đều $S.ABC$ có cạnh đáy $AB = %s\\text{ m}$ và cạnh bên $SA = %s\\text{ m}$.\\\\
Gọi $H$ là trung điểm của cạnh $AB$. Vì $\\Delta SAB$ cân tại $S$ nên $SH \\perp AB$ và $SH$ là trung đoạn của hình chóp.\\\\
Ta có: $AH = \\frac{1}{2}AB = \\frac{1}{2} \\cdot %s = %s\\text{ (m)}$.\\\\
Áp dụng định lí Pythagore vào tam giác $SAH$ vuông tại $H$, ta có:\\\\
$SH^2 = SA^2 - AH^2 = (%s)^2 - (%s)^2 = %s - %s = %s$\\\\
$SH = %s\\text{ (m)}$.\\\\
Nửa chu vi đáy của chiếc lều là:\\\\
$p = \\frac{3 \\cdot %s}{2} = %s\\text{ (m)}$.\\\\
Tổng diện tích $3$ mặt bên (diện tích xung quanh) của chiếc lều là:\\\\
$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\
Vì phần vải hao hụt do đường may chiếm $%s\\%%$ tổng diện tích các mặt bên nên diện tích vải bạt cần dùng là:\\\\
$S_{vải} = S_{xq} + %s\\%% \\cdot S_{xq} = %s \\cdot \\left(1 + \\frac{%s}{100}\\right) \\approx %s\\text{ (m}^2\\text{)}$.''' % (
            a_str, b_str,
            a_str, nua_a_str,
            b_str, nua_a_str, str(b**2).replace('.', ','), str(nua_a**2).replace('.', ','), str(d**2).replace('.', ','),
            d_str,
            a_str, p_str,
            p_str, d_str, sxq_str,
            hao_hut, hao_hut, sxq_str, hao_hut, s_vai_str
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
