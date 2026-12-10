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

def bt_dang6_p2_b1_c7_ds7(self):
    # Dạng 6: Bài toán biến đổi kích thước hình chữ nhật
    tang = random.choice([2, 3, 4])
    giam = random.choice([1, 2])
    a0 = random.choice([8, 10, 12])
    b0 = random.choice([5, 6, 7])
    dt_dau = a0 * b0
    dt_moi = (a0 + tang) * (b0 - giam)
    chenh_cv = 2 * (tang - giam)
    dau_cv = '+' if chenh_cv >= 0 else '-'
    abs_cv = abs(chenh_cv)
    str_cv = '2(a + b)' if chenh_cv == 0 else '2(a + b %s %s)' % (dau_cv, abs_cv)

    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4,0);\n'
        '\\coordinate (C) at (4,2.2);\n'
        '\\coordinate (D) at (0,2.2);\n'
        '\\coordinate (M) at (5.2,0);\n'
        '\\coordinate (N) at (5.2,1.5);\n'
        '\\coordinate (P) at (0,1.5);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (B)--(M)--(N)--(P);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (M) circle (1pt) node[below right] {$M$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$};\n'
        '\\fill (P) circle (1pt) node[left] {$P$};\n'
        '\\node[below] at (2,0) {$a$};\n'
        '\\node[left] at (0,1.1) {$b$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho hình chữ nhật $ABCD$ có chiều dài là $a\\text{ (cm)}$ và chiều rộng là $b\\text{ (cm)}$ ($a > b > %s$). Nếu tăng chiều dài thêm $%s\\text{ cm}$ và giảm chiều rộng đi $%s\\text{ cm}$ thì được hình chữ nhật mới $AMNP$.\\*' % (giam, tang, giam) + hinh_ve)

    nb_da_1_d = '\\True Chiều dài và chiều rộng của hình chữ nhật mới lần lượt là $a + %s\\text{ (cm)}$ và $b - %s\\text{ (cm)}$' % (tang, giam)
    nb_da_1_s = 'Chiều dài và chiều rộng của hình chữ nhật mới lần lượt là $a - %s\\text{ (cm)}$ và $b + %s\\text{ (cm)}$' % (tang, giam)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Vì chiều dài tăng thêm $%s\\text{ cm}$ và chiều rộng giảm đi $%s\\text{ cm}$ nên kích thước mới lần lượt là $a + %s\\text{ (cm)}$ và $b - %s\\text{ (cm)}$.' % (tang, giam, tang, giam))
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Biểu thức biểu thị diện tích hình chữ nhật mới là $(a + %s)(b - %s)\\text{ (cm}^2\\text{)}$' % (tang, giam)
    th_da_1_s = 'Biểu thức biểu thị diện tích hình chữ nhật mới là $ab + %s - %s\\text{ (cm}^2\\text{)}$' % (tang, giam)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Diện tích hình chữ nhật mới bằng tích chiều dài mới và chiều rộng mới nên có biểu thức là $(a + %s)(b - %s)\\text{ (cm}^2\\text{)}$.' % (tang, giam))
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Biểu thức biểu thị chu vi hình chữ nhật mới là $%s\\text{ (cm)}$' % str_cv
    vd_da_1_s = 'Biểu thức biểu thị chu vi hình chữ nhật mới là $a + b + %s\\text{ (cm)}$' % (tang - giam)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Chu vi hình chữ nhật mới là $2[(a + %s) + (b - %s)] = %s\\text{ (cm)}$.' % (tang, giam, str_cv))
    list_vd_2 = [loigiai_vd_1]

    if dt_moi < dt_dau:
        vdc_da_1_d = '\\True Khi $a = %s$ và $b = %s$, diện tích hình chữ nhật mới nhỏ hơn diện tích ban đầu $%s\\text{ cm}^2$' % (a0, b0, dt_dau - dt_moi)
        vdc_da_1_s = 'Khi $a = %s$ và $b = %s$, diện tích hình chữ nhật mới bằng diện tích ban đầu' % (a0, b0)
        loigiai_vdc_1 = ('Khi $a = %s, b = %s$: diện tích ban đầu là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$; diện tích mới là $(%s + %s)(%s - %s) = %s\\text{ (cm}^2\\text{)}$, nhỏ hơn ban đầu $%s\\text{ cm}^2$.' % (a0, b0, a0, b0, dt_dau, a0, tang, b0, giam, dt_moi, dt_dau - dt_moi))
    else:
        vdc_da_1_d = '\\True Khi $a = %s$ và $b = %s$, diện tích hình chữ nhật mới lớn hơn hoặc bằng diện tích ban đầu' % (a0, b0)
        vdc_da_1_s = 'Khi $a = %s$ và $b = %s$, diện tích hình chữ nhật mới nhỏ hơn diện tích ban đầu' % (a0, b0)
        loigiai_vdc_1 = ('Khi $a = %s, b = %s$: diện tích ban đầu là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$; diện tích mới là $(%s + %s)(%s - %s) = %s\\text{ (cm}^2\\text{)} \\ge %s\\text{ (cm}^2\\text{)}$.' % (a0, b0, a0, b0, dt_dau, a0, tang, b0, giam, dt_moi, dt_dau))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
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
