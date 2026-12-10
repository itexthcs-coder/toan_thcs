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

def bt_dang12_p2_b1_c7_ds7(self):
    # Dạng 12: Các biểu thức hình học của hình hộp chữ nhật
    x0 = random.choice([4, 5, 6])
    y0 = random.choice([2, 3])
    z0 = 2.5
    sxq_val = 2 * (x0 + y0) * z0
    stp_val = sxq_val + 2 * x0 * y0
    str_sxq = str(sxq_val).replace('.', ',').replace(',0', '')
    str_stp = str(stp_val).replace('.', ',').replace(',0', '')

    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4,0);\n'
        '\\coordinate (C) at (5.2,1);\n'
        '\\coordinate (D) at (1.2,1);\n'
        '\\coordinate (A1) at (0,2.2);\n'
        '\\coordinate (B1) at (4,2.2);\n'
        '\\coordinate (C1) at (5.2,3.2);\n'
        '\\coordinate (D1) at (1.2,3.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(C1)--(D1)--(A1)--cycle (A1)--(B1)--(C1) (B)--(B1);\n'
        '\\draw[line width=1pt, dashed] (A)--(D)--(C) (D)--(D1);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (A1) circle (1pt) node[above left] {$A\'$};\n'
        '\\fill (B1) circle (1pt) node[above] {$B\'$};\n'
        '\\fill (C1) circle (1pt) node[above right] {$C\'$};\n'
        '\\fill (D1) circle (1pt) node[above] {$D\'$};\n'
        '\\node[below] at (2,0) {$x$};\n'
        '\\node[below right] at (4.6,0.5) {$y$};\n'
        '\\node[left] at (0,1.1) {$z$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho hình hộp chữ nhật $ABCD.A\'B\'C\'D\'$ có chiều dài $x\\text{ (m)}$, chiều rộng $y\\text{ (m)}$ và chiều cao $z\\text{ (m)}$.\\*' + hinh_ve)

    nb_da_1_d = '\\True Biểu thức biểu thị thể tích hình hộp chữ nhật là $xyz\\text{ (m}^3\\text{)}$'
    nb_da_1_s = 'Biểu thức biểu thị thể tích hình hộp chữ nhật là $x + y + z\\text{ (m}^3\\text{)}$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Thể tích hình hộp chữ nhật bằng tích ba kích thước nên được biểu thị bởi biểu thức $xyz\\text{ (m}^3\\text{)}$.')
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Biểu thức biểu thị tổng độ dài tất cả các cạnh của hình hộp chữ nhật là $4(x + y + z)\\text{ (m)}$'
    th_da_1_s = 'Biểu thức biểu thị tổng độ dài tất cả các cạnh của hình hộp chữ nhật là $2(x + y + z)\\text{ (m)}$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Hình hộp chữ nhật có $12$ cạnh gồm $4$ chiều dài, $4$ chiều rộng và $4$ chiều cao nên tổng độ dài các cạnh là $4x + 4y + 4z = 4(x + y + z)\\text{ (m)}$.')
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Biểu thức biểu thị diện tích xung quanh của hình hộp chữ nhật là $2(x + y)z\\text{ (m}^2\\text{)}$'
    vd_da_1_s = 'Biểu thức biểu thị diện tích xung quanh của hình hộp chữ nhật là $(x + y)z\\text{ (m}^2\\text{)}$'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Diện tích xung quanh bằng chu vi đáy nhân chiều cao: $S_{xq} = 2(x + y)z\\text{ (m}^2\\text{)}$.')
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Khi $x = %s\\text{ m}$, $y = %s\\text{ m}$ và $z = 2,5\\text{ m}$, diện tích toàn phần của hình hộp chữ nhật bằng $%s\\text{ m}^2$' % (x0, y0, str_stp)
    vdc_da_1_s = 'Khi $x = %s\\text{ m}$, $y = %s\\text{ m}$ và $z = 2,5\\text{ m}$, diện tích toàn phần của hình hộp chữ nhật bằng $%s\\text{ m}^2$' % (x0, y0, str_sxq)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Diện tích toàn phần là $S_{tp} = 2(x + y)z + 2xy$. Thay $x = %s, y = %s, z = 2,5$, ta được: $S_{tp} = 2(%s + %s) \\cdot 2,5 + 2 \\cdot %s \\cdot %s = %s + %s = %s\\text{ (m}^2\\text{)}$.' % (x0, y0, x0, y0, x0, y0, str_sxq, 2 * x0 * y0, str_stp))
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
