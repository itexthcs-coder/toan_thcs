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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.denominator in (2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100):
            s = f"{float(val):g}".replace('.', ',')
            return s
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    if isinstance(val, (float, Decimal)):
        s = f"{val:g}".replace('.', ',')
        return s
    return str(val)

def bt_dang19_p4_b4_c9_hh8(self):
    # Dạng 19: Ứng dụng thực tế - Thiết kế giá đỡ chữ A cho bảng quảng cáo (làm tròn kết quả)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bc = random.choice([3, 4, 5, 6])
        ah = random.choice([2, 3, 4])
        hc = Decimal(bc) / Decimal(2)
        ac_sq = Decimal(ah)**2 + hc**2
        ac = ac_sq.sqrt()
        bk = (Decimal(ah) * Decimal(bc)) / ac
        bk_round = bk.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        s_amn = (Decimal(1) / Decimal(8)) * Decimal(bc) * Decimal(ah)

        s_hc = fmt_vn(hc)
        s_bk = fmt_vn(bk_round)
        s_samn = fmt_vn(s_amn)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.4,0);\n'
            '\\coordinate (H) at (2.2,0);\n'
            '\\coordinate (A) at (2.2,3.4);\n'
            '\\coordinate (K) at ($(A)!(B)!(C)$);\n'
            '\\coordinate (M) at ($(A)!0.5!(B)$);\n'
            '\\coordinate (N) at ($(A)!0.5!(C)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (B)--(K) (M)--(N);\n'
            '\\draw (H) rectangle ($(H)+(0.22,0.22)$);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (K) circle (1pt) node[above right] {$K$};\n'
            '\\fill (M) circle (1pt) node[left] {$M$};\n'
            '\\fill (N) circle (1pt) node[right] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Một xưởng cơ khí gia công khung sắt hình tam giác cân $ABC$ (cân tại $A$) làm giá đỡ cho một biển quảng cáo lớn, với cạnh đáy $BC = %s\\text{ m}$ và chiều cao $AH = %s\\text{ m}$ ($H \\in BC$). Để tăng độ cứng cáp, thợ hàn gắn thêm một thanh giằng $BK$ vuông góc với cạnh bên $AC$ ($K \\in AC$) và một thanh ngang $MN$ song song với mặt đất $BC$ đi qua trung điểm của $AH$ ($M \\in AB, N \\in AC$).\\\\
a) Tính chiều dài thanh giằng vuông góc $BK$ (làm tròn kết quả đến chữ số thập phân thứ hai).\\\\
b) Tính diện tích phần khung tam giác nhỏ $AMN$ phía trên thanh ngang.'''
            % (bc, ah)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $\\Delta ABC$ cân tại $A$ có đường cao $AH$ nên $H$ là trung điểm của $BC$, suy ra $HC = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ (m)}$.\\\\
Áp dụng định lí Pythagore cho $\\Delta AHC$ vuông tại $H$, ta có:\\\\
$AC = \\sqrt{AH^2 + HC^2} = \\sqrt{%s^2 + (%s)^2} = \\sqrt{%s}\\text{ (m)}$.\\\\
Xét hai tam giác vuông $\\Delta BKC$ (vuông tại $K$) và $\\Delta AHC$ (vuông tại $H$) có góc nhọn $\\widehat{C}$ chung.\\\\
Suy ra $\\Delta BKC \\backsim \\Delta AHC$ (một cặp góc nhọn bằng nhau).\\\\
Do đó $\\dfrac{BK}{AH} = \\dfrac{BC}{AC} \\Rightarrow BK = \\dfrac{AH \\cdot BC}{AC} = \\dfrac{%s \\cdot %s}{\\sqrt{%s}} \\approx %s\\text{ (m)}$.
\\item Gọi $I$ là giao điểm của $MN$ và $AH$. Vì $MN // BC$ và $AH \\perp BC$ nên $AI \\perp MN$.\\\\
Xét hai tam giác vuông $\\Delta AIM$ và $\\Delta AHB$ có góc nhọn $\\widehat{BAH}$ chung nên $\\Delta AIM \\backsim \\Delta AHB$, tương tự $\\Delta AIN \\backsim \\Delta AHC$.\\\\
Suy ra $\\Delta AMN \\backsim \\Delta ABC$ theo tỉ số đồng dạng $k = \\dfrac{AI}{AH} = \\dfrac{1}{2}$.\\\\
Diện tích $\\Delta ABC$ là: $S_{\\Delta ABC} = \\dfrac{1}{2} AH \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\
Vậy diện tích phần khung tam giác nhỏ $AMN$ là:\\\\
$S_{\\Delta AMN} = k^2 \\cdot S_{\\Delta ABC} = \\left(\\dfrac{1}{2}\\right)^2 \\cdot %s = %s\\text{ (m}^2\\text{)}$.
\\end{enumEX}'''
            % (hinh_ve, bc, s_hc, ah, s_hc, fmt_vn(ac_sq), ah, bc, fmt_vn(ac_sq), s_bk,
               ah, bc, fmt_vn(Fraction(ah*bc, 2)), fmt_vn(Fraction(ah*bc, 2)), s_samn)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
