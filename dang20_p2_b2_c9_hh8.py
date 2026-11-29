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


def bt_dang20_p2_b2_c9_hh8(self):
    # Dạng 20 (Thực tế): Cầu bập bênh trong công viên
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ca = Decimal(str(random.choice(['1.0', '1.2', '1.5'])))
        cb = ca * Decimal('2')
        ab = ca + cb
        cd = Decimal(str(random.choice(['0.5', '0.6', '0.7'])))
        bh = cd * Decimal('3')
        bh_sai = cd * Decimal('2')

        str_ca = str(ca).replace('.', ',')
        str_cb = str(cb).replace('.', ',')
        str_ab = str(ab).replace('.', ',')
        str_cd = str(cd).replace('.', ',')
        str_bh = str(bh).replace('.', ',')
        str_bh_sai = str(bh_sai).replace('.', ',')

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (D) at (1.6,0);\n'
            '\\coordinate (H) at (4.8,0);\n'
            '\\coordinate (C) at (1.6,0.9);\n'
            '\\coordinate (B) at (4.8,2.7);\n'
            '\\draw[line width=1pt] (A)--(H) (A)--(B) (C)--(D) (B)--(H);\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (C) circle (1pt) node[above left] {$C$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Một chiếc bập bênh có thanh ván $AB$ dài $%s\\text{ m}$ đặt trên trụ đỡ $CD$ thẳng đứng vuông góc với mặt đất tại $D$ ($C$ là điểm tựa trên thanh ván). Biết trụ đỡ $CD$ cao $%s\\text{ m}$ và chia thanh ván theo tỉ lệ $CA : CB = 1 : 2$. Khi đầu $A$ chạm mặt đất thì đầu $B$ được nâng lên độ cao $BH$ so với mặt đất ($H \\in AD$).\\
%s''' % (str_ab, str_cd, hinh_ve)
        )

        # Mệnh đề a (Nhận biết)
        nb_da_1_d = '\\True Độ dài đoạn thanh ván $CA = %s\\text{ m}$ và $CB = %s\\text{ m}$' % (str_ca, str_cb)
        nb_da_1_s = 'Độ dài đoạn thanh ván $CA = %s\\text{ m}$ và $CB = %s\\text{ m}$' % (str_cb, str_ca)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        nb_da_1 = random.choice(list_nb_da_1)
        list_nb_1 = [nb_da_1]
        loigiai_nb_1 = (
            '''Vì $CA : CB = 1 : 2$ và $CA + CB = AB = %s\\text{ m}$ nên $CA = \\dfrac{%s}{3} = %s\\text{ (m)}$ và $CB = 2 \\cdot %s = %s\\text{ (m)}$.'''
            % (str_ab, str_ab, str_ca, str_ca, str_cb)
        )
        list_nb_2 = [loigiai_nb_1]

        # Mệnh đề b (Thông hiểu)
        th_da_1_d = '\\True Hai tam giác vuông $ACD$ và $ABH$ đồng dạng với nhau theo trường hợp góc – góc'
        th_da_1_s = 'Hai tam giác vuông $ACD$ và $ABH$ đồng dạng với nhau theo trường hợp cạnh – cạnh – cạnh'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        th_da_1 = random.choice(list_th_da_1)
        list_th_1 = [th_da_1]
        loigiai_th_1 = (
            '''Xét hai tam giác vuông $ACD$ và $ABH$ có $\\widehat{ADC} = \\widehat{AHB} = 90^\\circ$ và góc $A$ chung.\\
Suy ra $\\triangle ACD \\backsim \\triangle ABH$ (g.g).'''
        )
        list_th_2 = [loigiai_th_1]

        # Mệnh đề c (Vận dụng)
        vd_da_1_d = '\\True Tỉ số đồng dạng của $\\triangle ACD$ và $\\triangle ABH$ là $\\dfrac{1}{3}$'
        vd_da_1_s = 'Tỉ số đồng dạng của $\\triangle ACD$ và $\\triangle ABH$ là $\\dfrac{1}{2}$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        vd_da_1 = random.choice(list_vd_da_1)
        list_vd_1 = [vd_da_1]
        loigiai_vd_1 = (
            '''Tỉ số đồng dạng của $\\triangle ACD$ và $\\triangle ABH$ là $k = \\dfrac{AC}{AB} = \\dfrac{%s}{%s} = \\dfrac{1}{3}$.'''
            % (str_ca, str_ab)
        )
        list_vd_2 = [loigiai_vd_1]

        # Mệnh đề d (Vận dụng cao)
        vdc_da_1_d = '\\True Độ cao tối đa $BH$ mà đầu $B$ nâng lên được so với mặt đất là $%s\\text{ m}$' % str_bh
        vdc_da_1_s = 'Độ cao tối đa $BH$ mà đầu $B$ nâng lên được so với mặt đất là $%s\\text{ m}$' % str_bh_sai
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        vdc_da_1 = random.choice(list_vdc_da_1)
        list_vdc_1 = [vdc_da_1]
        loigiai_vdc_1 = (
            '''Vì $\\triangle ACD \\backsim \\triangle ABH$ nên $\\dfrac{CD}{BH} = \\dfrac{AC}{AB} = \\dfrac{1}{3}$.\\
Suy ra $BH = 3 \\cdot CD = 3 \\cdot %s = %s\\text{ (m)}$.''' % (str_cd, str_bh)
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
