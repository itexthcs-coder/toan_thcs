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

def bt_dang20_p2_b3_c9_hh8(self):
    # Dạng 20 (Thực tế): Thiết kế kèo mái nhà hình tam giác cân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_mai = [(3, 4, 5), (6, 8, 10), (5, 12, 13)]
        cao, nua_rong, suon = random.choice(bo_mai)
        rong = 2 * nua_rong
        tong_keo = 2 * suon

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (6,0);\n'
            '\\coordinate (H) at (3,0);\n'
            '\\coordinate (A) at (3,2.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt, dashed] (A)--(H);\n'
            '\\draw[line width=1pt] (3,0.25)--(3.25,0.25)--(3.25,0);\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\node[right] at (3,1.1) {$%s\\text{ m}$};\n'
            '\\node[below] at (3,-0.3) {$BC = %s\\text{ m}$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}' % (cao, rong)
        )

        noidungcauhoi = (
            '''Một mái nhà hình tam giác cân $ABC$ (cân tại đỉnh nóc $A$) có chiều rộng mặt sàn ngang $BC = %s\\text{ m}$ và chiều cao từ mặt sàn lên đến đỉnh nóc nhà là $AH = %s\\text{ m}$ như hình vẽ.%s'''
            % (rong, cao, hinh_ve)
        )

        # Ý a (nb)
        nb_da_1_d = '\\True Chiều dài mỗi bên sườn mái nhà ($AB$ và $AC$) bằng $%s\\text{ m}$' % suon
        nb_da_1_s = 'Chiều dài mỗi bên sườn mái nhà ($AB$ và $AC$) bằng $%s\\text{ m}$' % (cao + nua_rong)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = '''Vì tam giác $ABC$ cân tại $A$ nên $BH = \\frac{BC}{2} = %s\\text{ m}$. Áp dụng định lí Pythagore cho tam giác $ABH$ vuông tại $H$, ta có $AB = AC = \\sqrt{%s^2 + %s^2} = %s\\text{ (m)}$.''' % (nua_rong, cao, nua_rong, suon)

        # Ý b (th)
        th_da_1_d = '\\True Tổng chiều dài hai thanh kèo chính tạo nên hai sườn mái là $%s\\text{ m}$' % tong_keo
        th_da_1_s = 'Tổng chiều dài hai thanh kèo chính tạo nên hai sườn mái là $%s\\text{ m}$' % suon
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = '''Tổng chiều dài hai thanh kèo chính là $AB + AC = %s + %s = %s\\text{ (m)}$.''' % (suon, suon, tong_keo)

        # Ý c (vd)
        vd_da_1_d = '\\True Góc tạo bởi hai sườn mái tại đỉnh nóc nhà $A$ không phải là góc vuông'
        vd_da_1_s = 'Góc tạo bởi hai sườn mái tại đỉnh nóc nhà $A$ là một góc vuông ($90^\\circ$)'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = '''Ta có $AB^2 + AC^2 = %s^2 + %s^2 = %s \\neq BC^2 = %s^2 = %s$, theo định lí Pythagore đảo thì góc $A$ không phải là góc vuông.''' % (suon, suon, 2 * suon**2, rong, rong**2)

        # Ý d (vdc)
        vdc_da_1_d = '\\True Nếu gia chủ muốn nâng chiều cao nóc nhà lên $%s\\text{ m}$ (giữ nguyên độ rộng sàn $%s\\text{ m}$) thì chiều dài mỗi bên sườn mái phải làm là $%s\\sqrt{2}\\text{ m}$' % (nua_rong, rong, nua_rong)
        vdc_da_1_s = 'Nếu gia chủ muốn nâng chiều cao nóc nhà lên $%s\\text{ m}$ (giữ nguyên độ rộng sàn $%s\\text{ m}$) thì chiều dài mỗi bên sườn mái phải làm là $%s\\text{ m}$' % (nua_rong, rong, rong)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = '''Khi chiều cao nóc nhà là $%s\\text{ m}$ và nửa độ rộng sàn là $%s\\text{ m}$, chiều dài mỗi sườn mái mới là $\\sqrt{%s^2 + %s^2} = \\sqrt{2 \\cdot %s^2} = %s\\sqrt{2}\\text{ (m)}$.''' % (nua_rong, nua_rong, nua_rong, nua_rong, nua_rong, nua_rong)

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
