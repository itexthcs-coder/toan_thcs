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


def bt_dang21_p1_b3_c5_hh9(self):
    def fmt_dec(d):
        return str(d).replace('.', ',')

    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        a = random.choice([4, 6, 8, 10, 12])
        s_val = math.pi * (a ** 2) / 8.0
        s_dung = Decimal(str(s_val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        s_quat = Decimal(str(math.pi * (a ** 2) / 4.0)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        s_ngoai = Decimal(str((a ** 2) - math.pi * (a ** 2) / 4.0)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        s_nham1 = (s_dung + Decimal('0.80')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        s_nham2 = (s_dung - Decimal('0.70')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (3.2,0);
\\coordinate (C) at (3.2,3.2);
\\coordinate (D) at (0,3.2);
\\fill[black!25] (A)--(D) arc (90:0:3.2) arc (0:180:1.6)--cycle;
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;
\\draw[line width=1pt] (D) arc (90:0:3.2);
\\draw[line width=1pt] (B) arc (0:180:1.6);
\\fill (A) circle (1pt) node[below left] {$A$};
\\fill (B) circle (1pt) node[below right] {$B$};
\\fill (C) circle (1pt) node[above right] {$C$};
\\fill (D) circle (1pt) node[above left] {$D$};
\\end{tikzpicture}
\\end{center}''')

        du = ['$%s\\text{ cm}^2$' % fmt_dec(s_dung)]
        da = random.choice(du)

        s_pool = [s_quat, s_ngoai, s_nham1, s_nham2]
        s = []
        for val in s_pool:
            if val > 0 and val != s_dung:
                cand = '$%s\\text{ cm}^2$' % fmt_dec(val)
                if cand != da and cand not in s:
                    s.append(cand)

        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)

        # Câu hỏi
        noidungcauhoi = ('''Cho hình vuông $ABCD$ có cạnh bằng $%s\\text{ cm}$. Phần hình phẳng được tô đen giới hạn bởi cung tròn tâm $A$ bán kính $%s\\text{ cm}$ nằm trong hình vuông và nửa đường tròn đường kính $AB$ (như hình vẽ). Diện tích phần tô đen gần nhất với giá trị nào dưới đây?%s'''
                         % (a, a, hinh_ve))

        # Các đáp án
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)

        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)

        # Nội dung lời giải
        tu_s1, mau_s1 = Rational(a ** 2, 4).p, Rational(a ** 2, 4).q
        tu_s2, mau_s2 = Rational(a ** 2, 8).p, Rational(a ** 2, 8).q
        s1_tex = '%s\\pi' % tu_s1 if mau_s1 == 1 else '\\dfrac{%s\\pi}{%s}' % (tu_s1, mau_s1)
        s2_tex = '%s\\pi' % tu_s2 if mau_s2 == 1 else '\\dfrac{%s\\pi}{%s}' % (tu_s2, mau_s2)
        r_nua = Rational(a, 2)
        r_nua_str = str(r_nua.p) if r_nua.q == 1 else latex(r_nua)

        loigiai = ('''Diện tích hình quạt tròn tâm $A$ bán kính $AB = %s\\text{ cm}$ ứng với cung $90^\\circ$ là:
$$S_1 = \\dfrac{1}{4}\\pi \\cdot %s^2 = %s\\text{ (cm}^2\\text{)}.$$
Nửa đường tròn đường kính $AB = %s\\text{ cm}$ có bán kính $R = %s\\text{ cm}$, nên có diện tích là:
$$S_2 = \\dfrac{1}{2}\\pi \\cdot %s^2 = %s\\text{ (cm}^2\\text{)}.$$
Diện tích phần tô đen là:
$$S = S_1 - S_2 = %s - %s = %s \\approx %s\\text{ (cm}^2\\text{)}.$$'''
                   % (a, a, s1_tex, a, r_nua_str, r_nua_str, s2_tex, s1_tex, s2_tex, s2_tex, fmt_dec(s_dung)))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
