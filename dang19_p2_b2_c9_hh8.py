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


def bt_dang19_p2_b2_c9_hh8(self):
    # Dạng 19 (Thực tế): Xác định góc nhìn camera an ninh qua bản vẽ tỉ lệ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_canh = [(4, 6, 8), (6, 8, 10), (4, 8, 10), (6, 10, 12)]
        ab, ca, cb = random.choice(bo_canh)
        ab_ve = ab // 2
        ca_ve = ca // 2
        cb_ve = cb // 2
        ab_ve_sai = ab_ve + 1

        ab_moi = (ab * 3) // 2
        ca_moi = (ca * 3) // 2
        cb_moi = (cb * 3) // 2
        ab_moi_sai = ab_moi + 2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (C) at (0,2.4);\n'
            '\\coordinate (A) at (4.2,2.4);\n'
            '\\coordinate (B) at (4.2,0);\n'
            '\\draw[line width=1pt] (C)--(A)--(B)--cycle;\n'
            '\\fill (C) circle (1pt) node[left] {$C$};\n'
            '\\fill (A) circle (1pt) node[above right] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_ty_le = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            'Kích thước & Cạnh $AB$ & Cạnh $CA$ & Cạnh $CB$ \\\\ \n'
            '\\hline\n'
            'Thực tế (m) & $%s$ & $%s$ & $%s$ \\\\ \n'
            '\\hline\n'
            'Bản vẽ $1:200$ (cm) & $%s$ & $%s$ & $%s$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (ab, ca, cb, ab_ve, ca_ve, cb_ve)

        noidungcauhoi = (
            '''Một camera an ninh gắn tại góc tường $C$ quan sát toàn bộ cổng ra vào rộng $AB = %s\\text{ m}$. Kỹ thuật viên đo được khoảng cách từ camera đến hai mép cổng lần lượt là $CA = %s\\text{ m}$ và $CB = %s\\text{ m}$. Để đo góc quét $\\widehat{ACB}$ của camera, kỹ thuật viên vẽ một tam giác $A'B'C'$ trên bản vẽ tỉ lệ $1:200$.\\
%s
%s''' % (ab, ca, cb, bang_ty_le, hinh_ve)
        )

        # Mệnh đề a (Nhận biết)
        nb_da_1_d = '''\\True Độ dài ba cạnh của tam giác $A'B'C'$ trên bản vẽ lần lượt là $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$''' % (ab_ve, ca_ve, cb_ve)
        nb_da_1_s = '''Độ dài ba cạnh của tam giác $A'B'C'$ trên bản vẽ lần lượt là $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$''' % (ab_ve_sai, ca_ve, cb_ve)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        nb_da_1 = random.choice(list_nb_da_1)
        list_nb_1 = [nb_da_1]
        loigiai_nb_1 = (
            '''Đổi đơn vị: $AB = %s\\text{ m} = %s\\text{ cm}$, $CA = %s\\text{ m} = %s\\text{ cm}$, $CB = %s\\text{ m} = %s\\text{ cm}$.\\
Chia cho $200$ theo tỉ lệ bản vẽ ta được: $A'B' = %s\\text{ cm}$, $C'A' = %s\\text{ cm}$, $C'B' = %s\\text{ cm}$.'''
            % (ab, ab * 100, ca, ca * 100, cb, cb * 100, ab_ve, ca_ve, cb_ve)
        )
        list_nb_2 = [loigiai_nb_1]

        # Mệnh đề b (Thông hiểu)
        th_da_1_d = '''\\True Hai tam giác $A'B'C'$ và $ABC$ đồng dạng theo trường hợp cạnh – cạnh – cạnh'''
        th_da_1_s = '''Hai tam giác $A'B'C'$ và $ABC$ đồng dạng theo trường hợp góc – góc'''
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        th_da_1 = random.choice(list_th_da_1)
        list_th_1 = [th_da_1]
        loigiai_th_1 = (
            '''''Ba cạnh của tam giác $A'B'C'$ tỉ lệ với ba cạnh của tam giác $ABC$ cùng theo tỉ số $\\dfrac{1}{200}$ nên $\\triangle A'B'C' \\backsim \\triangle ABC$ (c.c.c).'''''
        )
        list_th_2 = [loigiai_th_1]

        # Mệnh đề c (Vận dụng)
        vd_da_1_d = '''\\True Góc quét $\\widehat{ACB}$ của camera bằng số đo góc $\\widehat{A'C'B'}$ đo được trên bản vẽ'''
        vd_da_1_s = '''Góc quét $\\widehat{ACB}$ của camera gấp $200$ lần góc $\\widehat{A'C'B'}$ trên bản vẽ'''
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        vd_da_1 = random.choice(list_vd_da_1)
        list_vd_1 = [vd_da_1]
        loigiai_vd_1 = (
            '''''Vì $\\triangle A'B'C' \\backsim \\triangle ABC$ nên hai góc tương ứng bằng nhau: $\\widehat{ACB} = \\widehat{A'C'B'}$.'''''
        )
        list_vd_2 = [loigiai_vd_1]

        # Mệnh đề d (Vận dụng cao)
        vdc_da_1_d = '\\True Nếu giữ nguyên góc quét tại $C$ nhưng lùi camera ra xa với $CA_1 = %s\\text{ m}$, $CB_1 = %s\\text{ m}$ thì vùng quan sát ngang $A_1B_1 = %s\\text{ m}$' % (ca_moi, cb_moi, ab_moi)
        vdc_da_1_s = 'Nếu giữ nguyên góc quét tại $C$ nhưng lùi camera ra xa với $CA_1 = %s\\text{ m}$, $CB_1 = %s\\text{ m}$ thì vùng quan sát ngang $A_1B_1 = %s\\text{ m}$' % (ca_moi, cb_moi, ab_moi_sai)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        vdc_da_1 = random.choice(list_vdc_da_1)
        list_vdc_1 = [vdc_da_1]
        loigiai_vdc_1 = (
            '''Xét $\\triangle CA_1B_1$ và $\\triangle CAB$ có góc $C$ chung và $\\dfrac{CA_1}{CA} = \\dfrac{CB_1}{CB} = \\dfrac{3}{2}$ nên $\\triangle CA_1B_1 \\backsim \\triangle CAB$ (c.g.c).\\
Suy ra $\\dfrac{A_1B_1}{AB} = \\dfrac{3}{2} \\Rightarrow A_1B_1 = %s \\cdot \\dfrac{3}{2} = %s\\text{ (m)}$.'''
            % (ab, ab_moi)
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
