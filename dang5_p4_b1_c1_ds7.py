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


def bt_dang5_p4_b1_c1_ds7(self):
    # Dạng 5: Kiểm tra điều kiện kẹp trong khoảng số hữu tỉ qua bài toán sai số kĩ thuật
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        dk_chuan = random.choice([20, 25, 30])
        noidungcauhoi = (
            'Một bản vẽ kĩ thuật quy định đường kính tiêu chuẩn của một trục thép là $%s\\text{ mm}$, với sai số cho phép nằm trong đoạn từ $-0,05\\text{ mm}$ đến $+0,05\\text{ mm}$. Kết quả kiểm tra độ lệch đường kính của bốn trục thép thành phẩm được ghi lại như sau:\\\\'
            '\\begin{center}'
            '\\begin{tabular}{|c|c|c|c|c|}'
            '\\hline '
            'Trục thép & Trục $1$ & Trục $2$ & Trục $3$ & Trục $4$ \\\\ '
            '\\hline '
            'Độ lệch ($\\text{mm}$) & $-\\dfrac{1}{25}$ & $0,06$ & $-\\dfrac{3}{50}$ & $\\dfrac{9}{200}$ \\\\ '
            '\\hline '
            '\\end{tabular}'
            '\\end{center}'
            'Xét tính đúng sai của các khẳng định sau:'
            % dk_chuan
        )

        nb_da_1_d = '\\True Độ lệch của Trục $1$ viết dưới dạng số thập phân là $-0,04\\text{ mm}$'
        nb_da_1_s = 'Độ lệch của Trục $1$ viết dưới dạng số thập phân là $-0,25\\text{ mm}$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta có $-\\dfrac{1}{25} = -\\dfrac{4}{100} = -0,04$ ($\\text{mm}$).'

        th_da_1_d = '\\True Trục $3$ có đường kính nhỏ hơn mức tối thiểu cho phép'
        th_da_1_s = 'Trục $3$ đạt tiêu chuẩn kĩ thuật vì $-\\dfrac{3}{50} > -0,05$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ta có $-\\dfrac{3}{50} = -0,06$. Vì $-0,06 < -0,05$ nên Trục $3$ có đường kính nhỏ hơn mức tối thiểu cho phép.'

        vd_da_1_d = '\\True Đường kính thực tế của Trục $4$ là $%s,045\\text{ mm}$' % dk_chuan
        vd_da_1_s = 'Đường kính thực tế của Trục $4$ là $%s,45\\text{ mm}$' % dk_chuan
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Ta có $\\dfrac{9}{200} = \\dfrac{45}{1000} = 0,045\\text{ mm}$. Vậy đường kính thực tế của Trục $4$ là $%s + 0,045 = %s,045\\text{ mm}$.' % (dk_chuan, dk_chuan)

        vdc_da_1_d = '\\True Trong bốn trục thép được kiểm tra, có đúng hai trục đạt tiêu chuẩn kĩ thuật'
        vdc_da_1_s = 'Trong bốn trục thép được kiểm tra, có ba trục đạt tiêu chuẩn kĩ thuật'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Quy đổi độ lệch: Trục $1$ là $-0,04$ (đạt vì $-0,05 \\le -0,04 \\le 0,05$); Trục $2$ là $0,06 > 0,05$ (loại); Trục $3$ là $-0,06 < -0,05$ (loại); Trục $4$ là $0,045$ (đạt vì $-0,05 \\le 0,045 \\le 0,05$). Vậy có đúng $2$ trục đạt tiêu chuẩn.'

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
