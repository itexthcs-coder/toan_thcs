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


def fmt_vn(val):
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def round_vn(val, dec='0.1'):
    d = Decimal(str(val)).quantize(Decimal(dec), rounding=ROUND_HALF_UP)
    return fmt_vn(d)

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang19_p2_b3_c9_hh8(self):
    # Dạng 19 (Thực tế): Khoảng cách giữa hai tàu thủy chạy theo hai hướng vuông góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_vt = [(24, 18, 30), (16, 12, 20), (32, 24, 40), (20, 15, 25)]
        v1, v2, v_tong = random.choice(bo_vt)
        kc_2h = 2 * v_tong
        kc_25h = fmt_vn(Decimal(str(v_tong)) * Decimal('2.5'))

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (4,0);\n'
            '\\coordinate (B) at (0,3);\n'
            '\\draw[line width=1pt, ->] (O)--(4.8,0) node[right] {Đông};\n'
            '\\draw[line width=1pt, ->] (O)--(0,3.6) node[above] {Bắc};\n'
            '\\draw[line width=1pt, dashed] (A)--(B);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Hai chiếc tàu thủy cùng xuất phát từ một bến cảng $O$. Tàu thứ nhất chạy thẳng về hướng Đông với vận tốc $%s\\text{ km/h}$. Tàu thứ hai chạy thẳng về hướng Bắc với vận tốc $%s\\text{ km/h}$ (hướng Đông và hướng Bắc vuông góc với nhau) như hình vẽ.%s'''
            % (v1, v2, hinh_ve)
        )

        # Ý a (nb)
        nb_da_1_d = '\\True Sau $1$ giờ, tàu thứ nhất cách cảng $%s\\text{ km}$ và tàu thứ hai cách cảng $%s\\text{ km}$' % (v1, v2)
        nb_da_1_s = 'Sau $1$ giờ, tàu thứ nhất cách cảng $%s\\text{ km}$ và tàu thứ hai cách cảng $%s\\text{ km}$' % (v2, v1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = '''Quãng đường mỗi tàu đi được sau $1$ giờ là $OA = %s \\cdot 1 = %s\\text{ (km)}$ và $OB = %s \\cdot 1 = %s\\text{ (km)}$.''' % (v1, v1, v2, v2)

        # Ý b (th)
        th_da_1_d = '\\True Khoảng cách đường chim bay giữa hai tàu sau $1$ giờ là $%s\\text{ km}$' % v_tong
        th_da_1_s = 'Khoảng cách đường chim bay giữa hai tàu sau $1$ giờ là $%s\\text{ km}$' % (v1 + v2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = '''Vì hai hướng đi vuông góc với nhau nên tam giác $OAB$ vuông tại $O$. Khoảng cách giữa hai tàu sau $1$ giờ là $AB = \\sqrt{%s^2 + %s^2} = %s\\text{ (km)}$.''' % (v1, v2, v_tong)

        # Ý c (vd)
        vd_da_1_d = '\\True Sau $2$ giờ kể từ lúc xuất phát, khoảng cách giữa hai tàu là $%s\\text{ km}$' % kc_2h
        vd_da_1_s = 'Sau $2$ giờ kể từ lúc xuất phát, khoảng cách giữa hai tàu là $%s\\text{ km}$' % (v1 + v2)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = '''Sau $2$ giờ, hai tàu cách cảng lần lượt là $%s\\text{ km}$ và $%s\\text{ km}$, nên khoảng cách giữa hai tàu là $\\sqrt{%s^2 + %s^2} = %s\\text{ (km)}$.''' % (2 * v1, 2 * v2, 2 * v1, 2 * v2, kc_2h)

        # Ý d (vdc)
        vdc_da_1_d = '\\True Nếu bộ đàm trên hai tàu có tầm liên lạc tối đa là $%s\\text{ km}$ thì sau $2,5\\text{ giờ}$ kể từ lúc xuất phát, hai tàu vẫn có thể liên lạc được với nhau' % kc_25h
        vdc_da_1_s = 'Nếu bộ đàm trên hai tàu có tầm liên lạc tối đa là $%s\\text{ km}$ thì sau $3\\text{ giờ}$ kể từ lúc xuất phát, hai tàu vẫn có thể liên lạc được với nhau' % kc_25h
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Sau $2,5\\text{ giờ}$, tàu thứ nhất đi được $%s \\cdot 2,5 = %s\\text{ (km)}$, tàu thứ hai đi được $%s \\cdot 2,5 = %s\\text{ (km)}$.\\\\
Khoảng cách giữa hai tàu lúc này là $\\sqrt{(%s)^2 + (%s)^2} = %s\\text{ (km)}$, vừa đúng bằng tầm liên lạc tối đa nên hai tàu vẫn liên lạc được.'''
            % (v1, fmt_vn(Decimal(str(v1)) * Decimal('2.5')), v2, fmt_vn(Decimal(str(v2)) * Decimal('2.5')), fmt_vn(Decimal(str(v1)) * Decimal('2.5')), fmt_vn(Decimal(str(v2)) * Decimal('2.5')), kc_25h)
        )

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= count_true_answers(answers) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))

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
