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


def bt_dang20_p2_b1_c8_ds9(self):
    m, n = random.sample([3, 4, 5, 6], 2)
    total = m * n
    total_wrong = m + n
    inner = (m - 2) * (n - 2)
    border = total - inner
    border_wrong = 2 * m + 2 * n
    diag = min(m, n)
    diag_wrong = max(m, n)
    h_set = '; '.join(str(i) for i in range(1, m + 1))
    c_set = '; '.join(str(i) for i in range(1, n + 1))
    diag_set = '; '.join('(%s, %s)' % (i, i) for i in range(1, diag + 1))
    wrong_range_str = '; '.join(str(i) for i in range(1, min(m, n) + 1))

    noidungcauhoi = (
        'Trong một trò chơi trí tuệ, người chơi có một bàn cờ hình chữ nhật kích thước $%s \\times %s$ gồm $%s$ ô vuông đơn vị (đánh tọa độ hàng từ $1$ đến $%s$, cột từ $1$ đến $%s$). Máy tính chọn ngẫu nhiên một ô vuông trên bàn cờ để đặt kho báu.'
        % (m, n, total, m, n)
    )
    # Ý 1
    st_1_d = '\\True Mỗi kết quả của phép thử là một cặp tọa độ $(h, c)$ với $h \\in \\{%s\\}$ và $c \\in \\{%s\\}$' % (h_set, c_set)
    st_1_s = 'Mỗi kết quả của phép thử là một cặp tọa độ $(h, c)$ với $h, c \\in \\{%s\\}$' % wrong_range_str
    sol_1_d = 'Đúng. Bàn cờ có $%s$ hàng và $%s$ cột nên mỗi ô được xác định duy nhất bởi cặp $(h, c)$.' % (m, n)
    if m < n:
        sol_1_s = 'Sai. Bàn cờ có tới $%s$ cột nên $c \\in \\{%s\\}$.' % (n, c_set)
    else:
        sol_1_s = 'Sai. Bàn cờ có tới $%s$ hàng nên $h \\in \\{%s\\}$.' % (m, h_set)
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]
    # Ý 2
    st_2_d = '\\True Không gian mẫu của phép thử có $%s$ phần tử' % total
    st_2_s = 'Không gian mẫu của phép thử có $%s$ phần tử' % total_wrong
    sol_2_d = 'Đúng. Bàn cờ gồm $%s \\cdot %s = %s$ ô vuông đơn vị nên không gian mẫu có $%s$ phần tử.' % (m, n, total, total)
    sol_2_s = 'Sai. Số phần tử của không gian mẫu là $%s \\cdot %s = %s$.' % (m, n, total)
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]
    # Ý 3
    st_3_d = '\\True Số kết quả mà kho báu nằm ở các ô viền ngoài cùng của bàn cờ là $%s$' % border
    st_3_s = 'Số kết quả mà kho báu nằm ở các ô viền ngoài cùng của bàn cờ là $%s$' % border_wrong
    sol_3_d = 'Đúng. Phần lõi bên trong có kích thước $%s \\times %s = %s$ ô, nên số ô viền ngoài cùng là $%s - %s = %s$ ô.' % (m - 2, n - 2, inner, total, inner, border)
    sol_3_s = 'Sai. Nếu đếm $%s + %s + %s + %s = %s$ thì bị tính trùng $4$ ô ở góc; số ô viền đúng là $%s - 4 = %s$ ô.' % (m, m, n, n, border_wrong, border_wrong, border)
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]
    # Ý 4
    st_4_d = '\\True Số kết quả mà kho báu nằm trên đường chéo chính (các ô có $h = c$) là $%s$' % diag
    st_4_s = 'Số kết quả mà kho báu nằm trên đường chéo chính (các ô có $h = c$) là $%s$' % diag_wrong
    sol_4_d = 'Đúng. Các ô có $h = c$ trên bàn cờ $%s \\times %s$ là $%s$, gồm $%s$ kết quả.' % (m, n, diag_set, diag)
    sol_4_s = 'Sai. Vì $h \\le %s$ và $c \\le %s$ nên chỉ có $%s$ ô thỏa mãn $h = c$.' % (m, n, diag)
    pair_4 = [(st_4_d, sol_4_d), (st_4_s, sol_4_s)]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c1 = random.choice(pair_1)
        c2 = random.choice(pair_2)
        c3 = random.choice(pair_3)
        c4 = random.choice(pair_4)
        answers = [c1[0], c2[0], c3[0], c4[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    shuffled_answers_nb = [c1[0]]
    shuffled_solutions_nb = [c1[1]]
    shuffled_answers_th = [c2[0]]
    shuffled_solutions_th = [c2[1]]
    shuffled_answers_vd = [c3[0]]
    shuffled_solutions_vd = [c3[1]]
    shuffled_answers_vdc = [c4[0]]
    shuffled_solutions_vdc = [c4[1]]

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
