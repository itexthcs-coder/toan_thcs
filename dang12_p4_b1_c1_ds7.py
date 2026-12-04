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

def fmt_vn(val, dec=2):
    d = Decimal(str(val)).quantize(Decimal('1.' + '0'*dec) if dec > 0 else Decimal('1'), rounding=ROUND_HALF_UP)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def bt_dang12_p4_b1_c1_ds7(self):
    # Dạng 12: Biểu diễn số hữu tỉ trên trục số với hình vẽ TikZ chuẩn 1pt black
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        tu_m = random.choice([5, 7])
        noidungcauhoi = (
            'Trên trục số nằm ngang, đoạn thẳng từ điểm $-1$ đến điểm $2$ được chia thành $12$ đoạn nhỏ bằng nhau như hình vẽ minh họa dưới đây. Điểm $M$ nằm bên trái gốc $O$ và cách gốc $O$ một khoảng bằng $%s$ đoạn nhỏ đó.\\\\'
            '\\begin{center}'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
            '\\draw[->, line width=1pt] (-4.5,0) -- (5.5,0);'
            '\\foreach \\x in {-4,-3,-2,-1,0,1,2,3,4,5,6,7,8} {'
            '  \\draw[line width=1pt] (\\x*0.6, -0.08) -- (\\x*0.6, 0.08);'
            '}'
            '\\fill (-4*0.6,0) circle (1pt) node[below=4pt] {$-1$};'
            '\\fill (0,0) circle (1pt) node[below=4pt] {$0$};'
            '\\fill (4*0.6,0) circle (1pt) node[below=4pt] {$1$};'
            '\\fill (8*0.6,0) circle (1pt) node[below=4pt] {$2$};'
            '\\end{tikzpicture}'
            '\\end{center}'
            'Xét tính đúng sai của các khẳng định sau:'
            % tu_m
        )

        nb_da_1_d = '\\True Đoạn thẳng từ điểm $-1$ đến điểm $2$ có độ dài bằng $3$ đơn vị cũ'
        nb_da_1_s = 'Đoạn thẳng từ điểm $-1$ đến điểm $2$ có độ dài bằng $1$ đơn vị cũ'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Khoảng cách từ điểm $-1$ đến điểm $2$ là $2 - (-1) = 3$ (đơn vị cũ).'

        th_da_1_d = '\\True Mỗi đoạn nhỏ ứng với đơn vị mới bằng $\\dfrac{1}{4}$ đơn vị cũ'
        th_da_1_s = 'Mỗi đoạn nhỏ ứng với đơn vị mới bằng $\\dfrac{1}{12}$ đơn vị cũ'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Chia $3$ đơn vị cũ thành $12$ đoạn nhỏ bằng nhau nên mỗi đoạn nhỏ bằng $\\dfrac{3}{12} = \\dfrac{1}{4}$ đơn vị cũ.'

        vd_da_1_d = '\\True Điểm $M$ biểu diễn số hữu tỉ $-\\dfrac{%s}{4}$' % tu_m
        vd_da_1_s = 'Điểm $M$ biểu diễn số hữu tỉ $\\dfrac{%s}{4}$' % tu_m
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Điểm $M$ nằm bên trái gốc $O$ (phần âm) và cách $O$ một đoạn bằng $%s$ đơn vị mới nên $M$ biểu diễn số hữu tỉ $-\\dfrac{%s}{4}$.' % (tu_m, tu_m)

        vdc_da_1_d = '\\True Số đối của số hữu tỉ biểu diễn bởi điểm $M$ là $%s$' % fmt_vn(Decimal(str(tu_m)) / Decimal('4'), 2)
        vdc_da_1_s = 'Số đối của số hữu tỉ biểu diễn bởi điểm $M$ là $-\\dfrac{4}{%s}$' % tu_m
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Số đối của $-\\dfrac{%s}{4}$ là $\\dfrac{%s}{4} = %s$.' % (tu_m, tu_m, fmt_vn(Decimal(str(tu_m)) / Decimal('4'), 2))

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            if 1 <= count_true_answers([nb_da_1, th_da_1, vd_da_1, vdc_da_1]) <= 3:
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
