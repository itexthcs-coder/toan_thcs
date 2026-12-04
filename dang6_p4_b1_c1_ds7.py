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


def bt_dang6_p4_b1_c1_ds7(self):
    # Dạng 6: Đối chiếu điều kiện khoảng giá trị số hữu tỉ qua bài toán độ pH đất trồng chè
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ph3 = fmt_vn(Decimal(str(random.choice([535, 542, 545]))) / Decimal('100'), 2)
        noidungcauhoi = (
            'Cây chè phát triển tốt nhất trên nền đất chua nhẹ có độ $\\text{pH}$ lớn hơn $4,5$ và nhỏ hơn $5,5$. Kết quả đo độ $\\text{pH}$ đất tại bốn khu đồi được thống kê trong bảng sau:\\\\'
            '\\begin{center}'
            '\\begin{tabular}{|c|c|c|c|c|}'
            '\\hline '
            'Khu vực & Đồi $1$ & Đồi $2$ & Đồi $3$ & Đồi $4$ \\\\ '
            '\\hline '
            'Độ $\\text{pH}$ & $4\\dfrac{3}{5}$ & $\\dfrac{22}{5}$ & $%s$ & $\\dfrac{28}{5}$ \\\\ '
            '\\hline '
            '\\end{tabular}'
            '\\end{center}'
            'Xét tính đúng sai của các khẳng định sau:'
            % ph3
        )

        nb_da_1_d = '\\True Độ $\\text{pH}$ của Đồi $1$ viết dưới dạng số thập phân là $4,6$'
        nb_da_1_s = 'Độ $\\text{pH}$ của Đồi $1$ viết dưới dạng số thập phân là $4,35$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta có $4\\dfrac{3}{5} = 4 + \\dfrac{3}{5} = 4 + 0,6 = 4,6$.'

        th_da_1_d = '\\True Đất ở Đồi $2$ có độ chua vượt mức cho phép vì $\\dfrac{22}{5} < 4,5$'
        th_da_1_s = 'Đất ở Đồi $2$ phù hợp để trồng chè vì $\\dfrac{22}{5} > 4,5$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ta có $\\dfrac{22}{5} = 4,4$. Vì $4,4 < 4,5$ nên độ $\\text{pH}$ ở Đồi $2$ thấp hơn ngưỡng cho phép.'

        vd_da_1_d = '\\True Đồi $4$ có độ $\\text{pH}$ cao nhất trong bốn khu đồi'
        vd_da_1_s = 'Đồi $3$ có độ $\\text{pH}$ cao nhất trong bốn khu đồi'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Ta có $\\dfrac{28}{5} = 5,6$. Vì $4,4 < 4,6 < %s < 5,6$ nên Đồi $4$ có độ $\\text{pH}$ cao nhất.' % ph3

        vdc_da_1_d = '\\True Có hai khu đồi không phù hợp để trồng chè là Đồi $2$ và Đồi $4$'
        vdc_da_1_s = 'Chỉ có một khu đồi không phù hợp để trồng chè là Đồi $4$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Đồi $1$ ($4,6$) và Đồi $3$ ($%s$) nằm trong khoảng từ $4,5$ đến $5,5$ nên phù hợp. Đồi $2$ ($4,4 < 4,5$) và Đồi $4$ ($5,6 > 5,5$) không phù hợp.' % ph3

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
