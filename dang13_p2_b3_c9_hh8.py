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

def bt_dang13_p2_b3_c9_hh8(self):
    # Dạng 13: Tính độ dài các cạnh và nhận dạng tam giác trên mặt phẳng tọa độ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Tạo tam giác vuông cân trên mặt phẳng tọa độ bằng vector (u, v) và (v, -u)
        vecs = [(3, 4, 5), (4, 3, 5), (1, 2, 0)]
        u, v, canh = random.choice([(3, 4, 5), (4, 3, 5)])
        xA = random.randint(0, 2)
        yA = random.randint(1, 3)
        xB = xA + u
        yB = yA + v
        xC = xA + v
        yC = yA - u

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.6, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=1cm, gray!40, very thin] (-1,-3) grid (7,7);\n'
            '\\draw[line width=1pt, ->] (-1,0)--(7,0) node[right] {$x$};\n'
            '\\draw[line width=1pt, ->] (0,-3)--(0,7) node[above] {$y$};\n'
            '\\coordinate (A) at (1,2);\n'
            '\\coordinate (B) at (4,6);\n'
            '\\coordinate (C) at (5,-1);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Trên mặt phẳng tọa độ $Oxy$ (đơn vị trên các trục là $1\\text{ cm}$), xét ba điểm $A(%s; %s)$, $B(%s; %s)$ và $C(%s; %s)$.%s'''
            % (xA, yA, xB, yB, xC, yC, hinh_ve)
        )

        # Ý a (nb)
        nb_da_1_d = '\\True Độ dài đoạn thẳng $AB$ bằng $%s\\text{ cm}$' % canh
        nb_da_1_s = 'Độ dài đoạn thẳng $AB$ bằng $%s\\text{ cm}$' % (u + v)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = '''Đoạn thẳng $AB$ là cạnh huyền của tam giác vuông có hai cạnh góc vuông bằng $|%s - %s| = %s\\text{ cm}$ và $|%s - %s| = %s\\text{ cm}$, nên $AB = \\sqrt{%s^2 + %s^2} = %s\\text{ (cm)}$.''' % (xB, xA, u, yB, yA, v, u, v, canh)

        # Ý b (th)
        th_da_1_d = '\\True Bình phương độ dài đoạn thẳng $AC$ bằng $%s\\text{ cm}^2$' % (canh**2)
        th_da_1_s = 'Bình phương độ dài đoạn thẳng $AC$ bằng $%s\\text{ cm}^2$' % (canh**2 + 10)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = '''Tương tự, $AC^2 = (%s - %s)^2 + (%s - %s)^2 = %s^2 + (-%s)^2 = %s\\text{ (cm}^2\\text{)}$.''' % (xC, xA, yC, yA, v, u, canh**2)

        # Ý c (vd)
        vd_da_1_d = '\\True Độ dài đoạn thẳng $BC$ bằng $%s\\sqrt{2}\\text{ cm}$' % canh
        vd_da_1_s = 'Độ dài đoạn thẳng $BC$ bằng $%s\\text{ cm}$' % (2 * canh)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = '''Ta có $BC^2 = (%s - %s)^2 + (%s - %s)^2 = %s^2 + (-%s)^2 = %s \\Rightarrow BC = %s\\sqrt{2}\\text{ (cm)}$.''' % (xC, xB, yC, yB, abs(xC - xB), abs(yC - yB), 2 * canh**2, canh)

        # Ý d (vdc)
        vdc_da_1_d = '\\True Tam giác $ABC$ là tam giác vuông cân tại đỉnh $A$'
        vdc_da_1_s = 'Tam giác $ABC$ là tam giác đều'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = '''Vì $AB = AC = %s\\text{ cm}$ và $AB^2 + AC^2 = %s + %s = %s = BC^2$ nên theo định lí Pythagore đảo, tam giác $ABC$ vuông cân tại $A$.''' % (canh, canh**2, canh**2, 2 * canh**2)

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
