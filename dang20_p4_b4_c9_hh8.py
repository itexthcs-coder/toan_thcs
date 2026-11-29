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

def bt_dang20_p4_b4_c9_hh8(self):
    # Dạng 20: Ứng dụng thực tế - Quy hoạch dốc xe lăn đạt chuẩn an toàn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        h_chuan = Decimal('0.5')
        l_chuan = Decimal('6.5')
        d_chuan = Decimal('6.0')
        k_mult = random.choice([Decimal('1.4'), Decimal('1.6'), Decimal('1.8'), Decimal('2.0')])
        h_thuc = (h_chuan * k_mult).normalize()
        l_dung = (l_chuan * k_mult).normalize()
        d_thuc = (d_chuan * k_mult + Decimal('0.4')).normalize()

        s_hchuan = fmt_vn(h_chuan)
        s_lchuan = fmt_vn(l_chuan)
        s_hthuc = fmt_vn(h_thuc)
        s_dthuc = fmt_vn(d_thuc)
        s_ldung = fmt_vn(l_dung)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (B) at (0,1.2);\n'
            '\\coordinate (A) at (4.5,0);\n'
            '\\draw[line width=1pt] (H)--(B)--(A)--cycle;\n'
            '\\draw (H) rectangle ($(H)+(0.22,0.22)$);\n'
            '\\fill (H) circle (1pt) node[below left] {$H$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (A) circle (1pt) node[below right] {$A$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Theo quy chuẩn xây dựng, đường dốc dành cho xe lăn phải đảm bảo góc nghiêng so với mặt đất không vượt quá góc dốc của một dốc chuẩn có chiều cao $%s\\text{ m}$ và chiều dài mặt nghiêng là $%s\\text{ m}$. Tại một nhà văn hóa, người ta xây một con dốc thẳng nối từ sân lên sảnh cao $%s\\text{ m}$, có khoảng cách nằm ngang từ chân dốc đến chân tường sảnh đo được là $%s\\text{ m}$.\\\\
a) Hỏi con dốc tại nhà văn hóa này có đạt chuẩn an toàn (góc dốc nhỏ hơn hoặc bằng góc dốc chuẩn) hay không? Giải thích bằng cách sử dụng tam giác vuông đồng dạng.\\\\
b) Nếu muốn giữ nguyên độ cao sảnh $%s\\text{ m}$ và làm con dốc có độ nghiêng bằng đúng góc dốc chuẩn thì chiều dài mặt nghiêng của con dốc phải là bao nhiêu mét?'''
            % (s_hchuan, s_lchuan, s_hthuc, s_dthuc, s_hthuc)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Mô hình hóa dốc chuẩn bởi $\\Delta A'H'B'$ vuông tại $H'$ có $B'H' = %s\\text{ m}$, $A'B' = %s\\text{ m}$.\\\\
Áp dụng định lí Pythagore cho $\\Delta A'H'B'$ vuông tại $H'$:\\\\
$A'H' = \\sqrt{A'B'^2 - B'H'^2} = \\sqrt{%s^2 - %s^2} = 6\\text{ (m)}$.\\\\
Giả sử một con dốc phụ trợ $\\Delta A_1HB$ vuông tại $H$ có cùng chiều cao $BH = %s\\text{ m}$ và đồng dạng với dốc chuẩn $\\Delta A'H'B'$.\\\\
Khi đó $\\dfrac{BH}{B'H'} = \\dfrac{A_1H}{A'H'} \\Rightarrow A_1H = \\dfrac{%s \\cdot 6}{%s} = %s\\text{ (m)}$.\\\\
Vì khoảng cách nằm ngang thực tế $AH = %s\\text{ m} > A_1H = %s\\text{ m}$ nên chân dốc $A$ nằm xa tường hơn $A_1$, do đó góc nghiêng $\\widehat{HAB} < \\widehat{HA_1B} = \\widehat{H'A'B'}$.\\\\
Vậy con dốc tại nhà văn hóa này hoàn toàn đạt chuẩn an toàn.
\\item Để con dốc $\\Delta AHB$ (vuông tại $H$) có độ nghiêng bằng đúng góc dốc chuẩn thì $\\widehat{HAB} = \\widehat{H'A'B'}$, suy ra $\\Delta AHB \\backsim \\Delta A'H'B'$ (một cặp góc nhọn bằng nhau).\\\\
Do đó ta có tỉ số cạnh huyền và cạnh góc vuông:\\\\
$\\dfrac{AB}{A'B'} = \\dfrac{BH}{B'H'} \\Rightarrow AB = \\dfrac{BH \\cdot A'B'}{B'H'} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (m)}$.\\\\
Vậy chiều dài mặt nghiêng của con dốc phải là $%s\\text{ m}$.
\\end{enumEX}'''
            % (hinh_ve, s_hchuan, s_lchuan, s_lchuan, s_hchuan, s_hthuc, s_hthuc, s_hchuan,
               fmt_vn(d_chuan * k_mult), s_dthuc, fmt_vn(d_chuan * k_mult), s_hthuc, s_lchuan, s_hchuan, s_ldung, s_ldung)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
