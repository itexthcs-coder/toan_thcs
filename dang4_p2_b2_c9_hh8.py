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


def bt_dang4_p2_b2_c9_hh8(self):
    # Dạng 4: Khai thác dãy tỉ số bằng nhau để chứng minh đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_he_so = [
            (2, 3, 4, 6, 4, 3),
            (3, 4, 6, 4, 3, 2)
        ]
        m1, m2, m3, hi, ik, kh = random.choice(bo_he_so)
        t_nhan = random.choice([2, 3])
        ab = hi * t_nhan
        bc = ik * t_nhan
        ca = kh * t_nhan
        chu_vi_abc = ab + bc + ca
        ab_sai = ab + random.choice([2, 3])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.2,2.4);\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (3.6,0);\n'
            '\\coordinate (H) at (5.4,1.6);\n'
            '\\coordinate (I) at (4.6,0);\n'
            '\\coordinate (K) at (7.0,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (H)--(I)--(K)--cycle;\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (H) circle (1pt) node[above] {$H$};\n'
            '\\fill (I) circle (1pt) node[left] {$I$};\n'
            '\\fill (K) circle (1pt) node[right] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho hai tam giác $ABC$ và $HIK$ thỏa mãn $%sAB = %sBC = %sCA$ và $HI = %s\\text{ cm}$, $IK = %s\\text{ cm}$, $KH = %s\\text{ cm}$.\\
%s''' % (m1, m2, m3, hi, ik, kh, hinh_ve)
        )

        # Mệnh đề a (Nhận biết)
        nb_da_1_d = '\\True $\\dfrac{AB}{%s} = \\dfrac{BC}{%s} = \\dfrac{CA}{%s}$' % (hi, ik, kh)
        nb_da_1_s = '$\\dfrac{AB}{%s} = \\dfrac{BC}{%s} = \\dfrac{CA}{%s}$' % (m1, m2, m3)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        nb_da_1 = random.choice(list_nb_da_1)
        list_nb_1 = [nb_da_1]
        bcnn = m1 * hi
        loigiai_nb_1 = (
            '''Chia các vế của đẳng thức $%sAB = %sBC = %sCA$ cho $%s$, ta được:\\
$\\dfrac{%sAB}{%s} = \\dfrac{%sBC}{%s} = \\dfrac{%sCA}{%s} \\Leftrightarrow \\dfrac{AB}{%s} = \\dfrac{BC}{%s} = \\dfrac{CA}{%s}$.'''
            % (m1, m2, m3, bcnn, m1, bcnn, m2, bcnn, m3, bcnn, hi, ik, kh)
        )
        list_nb_2 = [loigiai_nb_1]

        # Mệnh đề b (Thông hiểu)
        th_da_1_d = '\\True $\\triangle ABC \\backsim \\triangle HIK$ theo trường hợp cạnh – cạnh – cạnh'
        th_da_1_s = '$\\triangle ABC \\backsim \\triangle IHK$ theo trường hợp cạnh – cạnh – cạnh'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        th_da_1 = random.choice(list_th_da_1)
        list_th_1 = [th_da_1]
        loigiai_th_1 = (
            '''Ta có $HI = %s\\text{ cm}$, $IK = %s\\text{ cm}$, $KH = %s\\text{ cm}$ và $\\dfrac{AB}{%s} = \\dfrac{BC}{%s} = \\dfrac{CA}{%s}$.\\
Suy ra $\\dfrac{AB}{HI} = \\dfrac{BC}{IK} = \\dfrac{CA}{KH} = 1$. Do đó $\\triangle ABC \\backsim \\triangle HIK$ (c.c.c).'''
            % (hi, ik, kh, hi, ik, kh)
        )
        list_th_2 = [loigiai_th_1]

        # Mệnh đề c (Vận dụng)
        vd_da_1_d = '\\True Góc $\\widehat{BAC}$ có số đo bằng góc $\\widehat{IHK}$'
        vd_da_1_s = 'Góc $\\widehat{BAC}$ có số đo bằng góc $\\widehat{HIK}$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        vd_da_1 = random.choice(list_vd_da_1)
        list_vd_1 = [vd_da_1]
        loigiai_vd_1 = (
            '''Vì $\\triangle ABC \\backsim \\triangle HIK$ nên đỉnh $A$ tương ứng với đỉnh $H$.\\
Do đó hai góc tương ứng bằng nhau là $\\widehat{BAC} = \\widehat{IHK}$.'''
        )
        list_vd_2 = [loigiai_vd_1]

        # Mệnh đề d (Vận dụng cao)
        vdc_da_1_d = '\\True Nếu chu vi tam giác $ABC$ bằng $%s\\text{ cm}$ thì độ dài cạnh $AB$ bằng $%s\\text{ cm}$' % (chu_vi_abc, ab)
        vdc_da_1_s = 'Nếu chu vi tam giác $ABC$ bằng $%s\\text{ cm}$ thì độ dài cạnh $AB$ bằng $%s\\text{ cm}$' % (chu_vi_abc, ab_sai)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        vdc_da_1 = random.choice(list_vdc_da_1)
        list_vdc_1 = [vdc_da_1]
        loigiai_vdc_1 = (
            '''Áp dụng tính chất dãy tỉ số bằng nhau:\\
$\\dfrac{AB}{%s} = \\dfrac{BC}{%s} = \\dfrac{CA}{%s} = \\dfrac{AB + BC + CA}{%s + %s + %s} = \\dfrac{%s}{%s} = %s$.\\
Suy ra $AB = %s \\cdot %s = %s\\text{ (cm)}$.'''
            % (hi, ik, kh, hi, ik, kh, chu_vi_abc, hi + ik + kh, t_nhan, hi, t_nhan, ab)
        )
        list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    # Lặp đến khi đáp án có từ 1 đến 3 đúng
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)
        
        if 1 <= true_count <= 3:
            break

    # Gán lại vào list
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

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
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
