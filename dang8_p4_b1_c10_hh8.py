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


def bt_dang8_p4_b1_c10_hh8(self):
    # Dạng 8: Tính thể tích hình chóp tam giác đều có tất cả các cạnh bằng nhau (tứ diện đều)
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        a = random.choice([6, 9, 12, 15, 18])
        # Đường cao tứ diện đều: h = a * sqrt(6) / 3
        # S_day = a^2 * sqrt(3) / 4
        # V = a^3 * sqrt(2) / 12
        he_so_h = a // 3  # h = he_so_h * sqrt(6)
        h_val = (Decimal(str(he_so_h)) * Decimal(str(math.sqrt(6)))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        s_day_he_so = Fraction(a**2, 4)
        s_day_str = str(int(s_day_he_so)) if s_day_he_so.denominator == 1 else '\\frac{%s}{%s}' % (s_day_he_so.numerator, s_day_he_so.denominator)
        v_val = (Decimal(str(a**3)) * Decimal(str(math.sqrt(2))) / Decimal('12')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        h_str = str(h_val).replace('.', ',')
        v_str = str(v_val).replace('.', ',')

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

        noidungcauhoi = ('''Cho hình chóp tam giác đều $S.ABC$ có tất cả các cạnh bên và cạnh đáy đều bằng $%s\\text{ cm}$. Tính chiều cao $SO$ và thể tích của hình chóp (làm tròn các kết quả đến chữ số thập phân thứ hai).\\\\
%s''' % (a, hinh_ve))

        loigiai = ('''Gọi $H$ là trung điểm của cạnh $AB$. Vì các mặt bên và mặt đáy đều là các tam giác đều cạnh $%s\\text{ cm}$ nên đường cao mặt đáy $CH$ và trung đoạn $SH$ bằng nhau:\\\\
$CH = SH = \\sqrt{%s^2 - \\left(\\frac{%s}{2}\\right)^2} = \\sqrt{%s - \\frac{%s}{4}} = \\frac{%s\\sqrt{3}}{2}\\text{ (cm)}$.\\\\
Vì $O$ là trọng tâm tam giác đều $ABC$ nên:\\\\
$OH = \\frac{1}{3}CH = \\frac{1}{3} \\cdot \\frac{%s\\sqrt{3}}{2} = \\frac{%s\\sqrt{3}}{6}\\text{ (cm)}$.\\\\
Áp dụng định lí Pythagore vào tam giác $SOH$ vuông tại $O$, ta có:\\\\
$SO^2 = SH^2 - OH^2 = \\left(\\frac{%s\\sqrt{3}}{2}\\right)^2 - \\left(\\frac{%s\\sqrt{3}}{6}\\right)^2 = \\frac{3 \\cdot %s}{4} - \\frac{3 \\cdot %s}{36} = \\frac{2 \\cdot %s}{3}$\\\\
$SO = %s\\sqrt{6} \\approx %s\\text{ (cm)}$.\\\\
Diện tích mặt đáy $ABC$ là:\\\\
$S = \\frac{1}{2} \\cdot AB \\cdot CH = \\frac{1}{2} \\cdot %s \\cdot \\frac{%s\\sqrt{3}}{2} = %s\\sqrt{3}\\text{ (cm}^2\\text{)}$.\\\\
Thể tích của hình chóp tam giác đều $S.ABC$ là:\\\\
$V = \\frac{1}{3}S \\cdot SO = \\frac{1}{3} \\cdot %s\\sqrt{3} \\cdot %s\\sqrt{6} = \\frac{%s\\sqrt{2}}{12} \\approx %s\\text{ (cm}^3\\text{)}$.''' % (
            a,
            a, a, a**2, a**2, a,
            a, a,
            a, a, a**2, a**2, a**2,
            he_so_h, h_str,
            a, a, s_day_str,
            s_day_str, he_so_h, a**3, v_str
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
