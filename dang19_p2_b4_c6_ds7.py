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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        s_val = float(val)
        if round(s_val * 100) == s_val * 100:
            s = str(s_val).rstrip('0').rstrip('.')
            return s.replace('.', ',')
        if val < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)

def bt_dang19_p2_b4_c6_ds7(self):
    # Dạng 19: Vật lí ứng dụng: Quy tắc cân bằng đòn bẩy
    bo_db = [
        (12, 8, 100, 40, 60, 16, 80, 40),
        (15, 10, 100, 40, 60, 20, 80, 40),
        (18, 12, 150, 60, 90, 24, 120, 60),
        (10, 6, 80, 30, 50, 12, 60, 30)
    ]
    m1, m2, L, d1, d2, m2_moi, d1_moi, dich_chuyen = random.choice(bo_db)
    ts_d1_d2 = Fraction(d1, d2)
    ts_sai = Fraction(d2, d1)

    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (-2.5,0) -- (3.5,0);\n'
        '\\draw[line width=1pt] (0,0) -- (-0.3,-0.6) -- (0.3,-0.6) -- cycle;\n'
        '\\fill (0,0) circle (1pt) node[above=3pt] {$O$};\n'
        '\\draw[line width=1pt] (-2.2,0) -- (-2.2,-0.5);\n'
        '\\draw[line width=1pt] (-2.5,-0.5) rectangle (-1.9,-1.1);\n'
        '\\node[below] at (-2.2,-1.1) {$m_1$};\n'
        '\\draw[line width=1pt] (3.2,0) -- (3.2,-0.5);\n'
        '\\draw[line width=1pt] (2.9,-0.5) rectangle (3.5,-1.1);\n'
        '\\node[below] at (3.2,-1.1) {$m_2$};\n'
        '\\draw[line width=1pt, <->] (-2.2,0.35) -- (0,0.35) node[midway, above] {$d_1$};\n'
        '\\draw[line width=1pt, <->] (0,0.35) -- (3.2,0.35) node[midway, above] {$d_2$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một thanh đòn bẩy thẳng đồng chất có điểm tựa $O$. Người ta treo hai vật nặng có khối lượng $m_1\\text{ (kg)}$ và $m_2\\text{ (kg)}$ ở hai đầu đòn bẩy cách điểm tựa $O$ những khoảng tương ứng là $d_1\\text{ (cm)}$ và $d_2\\text{ (cm)}$. Khi đòn bẩy cân bằng, khối lượng vật treo và khoảng cách từ vật đó đến điểm tựa là hai đại lượng tỉ lệ nghịch ($m_1d_1 = m_2d_2$). Biết $m_1 = %s\\text{ kg}$, $m_2 = %s\\text{ kg}$ và chiều dài toàn bộ thanh đòn bẩy là $d_1 + d_2 = %s\\text{ cm}$.\n' % (m1, m2, L) + hinh_ve)

    # Ý a
    nb_da_1_d = '\\True Tỉ số khoảng cách $\\dfrac{d_1}{d_2}$ bằng $%s$' % fmt_vn(ts_d1_d2)
    nb_da_1_s = 'Tỉ số khoảng cách $\\dfrac{d_1}{d_2}$ bằng $%s$' % fmt_vn(ts_sai)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Từ $m_1d_1 = m_2d_2$, suy ra $\\dfrac{d_1}{d_2} = \\dfrac{m_2}{m_1} = \\dfrac{%s}{%s} = %s$.' % (m2, m1, fmt_vn(ts_d1_d2)))
    list_nb_2 = [loigiai_nb_1]

    # Ý b
    th_da_1_d = '\\True Vật nặng hơn phải treo ở vị trí gần điểm tựa $O$ hơn'
    th_da_1_s = 'Vật nặng hơn phải treo ở vị trí xa điểm tựa $O$ hơn'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Vì khối lượng và khoảng cách đến điểm tựa là hai đại lượng tỉ lệ nghịch nên vật có khối lượng lớn hơn ($m_1 > m_2$) thì khoảng cách đến điểm tựa nhỏ hơn ($d_1 < d_2$), tức là ở gần điểm tựa $O$ hơn.')
    list_th_2 = [loigiai_th_1]

    # Ý c
    vd_da_1_d = '\\True Khoảng cách từ vật $m_1$ đến điểm tựa $O$ là $%s\\text{ cm}$' % d1
    vd_da_1_s = 'Khoảng cách từ vật $m_1$ đến điểm tựa $O$ là $%s\\text{ cm}$' % d2
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Ta có $\\dfrac{d_1}{%s} = \\dfrac{d_2}{%s} = \\dfrac{d_1 + d_2}{%s + %s} = \\dfrac{%s}{%s} = %s$. Suy ra $d_1 = %s\\text{ cm}$ và $d_2 = %s\\text{ cm}$.' % (m2, m1, m2, m1, L, m1 + m2, L // (m1 + m2), d1, d2))
    list_vd_2 = [loigiai_vd_1]

    # Ý d
    vdc_da_1_d = '\\True Nếu thay vật $m_2$ bằng vật nặng $%s\\text{ kg}$ và giữ nguyên vị trí treo cũ của $m_2$, thì muốn đòn bẩy cân bằng lại, ta phải dịch chuyển vật $m_1$ ra xa điểm tựa $O$ thêm $%s\\text{ cm}$' % (m2_moi, dich_chuyen)
    vdc_da_1_s = 'Nếu thay vật $m_2$ bằng vật nặng $%s\\text{ kg}$ và giữ nguyên vị trí treo cũ của $m_2$, thì muốn đòn bẩy cân bằng lại, ta phải dịch chuyển vật $m_1$ lại gần điểm tựa $O$ thêm $%s\\text{ cm}$' % (m2_moi, dich_chuyen)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Khi thay $m_2$ bằng $%s\\text{ kg}$ tại khoảng cách $d_2 = %s\\text{ cm}$, khoảng cách mới của $m_1$ là $d_1\\prime = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm}$. Vậy phải dịch chuyển $m_1$ ra xa điểm tựa $O$ thêm $%s - %s = %s\\text{ cm}$.' % (m2_moi, d2, m2_moi, d2, m1, d1_moi, d1_moi, d1, dich_chuyen))
    list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)
        if 1 <= true_count <= 3:
            break

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
