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


def bt_dang12_p2_b1_c8_ds9(self):
    k = random.choice([3, 4, 5])
    digits = list(range(1, k + 1))
    digits_str = '; '.join(str(d) for d in digits)
    omega = list(itertools.product(digits, repeat=3))
    n_omega = len(omega)
    wrong_omega = 3 * k

    noidungcauhoi = (
        'Một chiếc khóa số vali có $3$ vòng xoay độc lập, mỗi vòng xoay chỉ gồm $%s$ chữ số $%s$. '
        'Một người quên mật khẩu nên xoay ngẫu nhiên cả $3$ vòng xoay để thử mở khóa.'
    ) % (k, digits_str)

    # Ý 1: Mô tả kết quả phép thử
    st_1_d = '\\True ' + ('Mỗi kết quả của phép thử là một bộ ba chữ số $(a, b, c)$ với $a, b, c \\in \\{%s\\}$' % digits_str)
    st_1_s = ('Mỗi kết quả của phép thử là một bộ ba chữ số đôi một khác nhau từ tập $\\{%s\\}$' % digits_str)
    sol_1_d = ('Đúng. Các vòng xoay hoạt động độc lập nên các chữ số trên ba vòng có thể trùng nhau.')
    sol_1_s = ('Sai. Mật khẩu khóa số cho phép các chữ số lặp lại, ví dụ $(1, 1, 1)$.')
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]

    # Ý 2: Số phần tử không gian mẫu
    st_2_d = '\\True ' + ('Không gian mẫu của phép thử có $%s$ phần tử' % n_omega)
    st_2_s = ('Không gian mẫu của phép thử có $%s$ phần tử' % wrong_omega)
    sol_2_d = ('Đúng. Mỗi vòng xoay có $%s$ lựa chọn nên $3$ vòng xoay có $%s \\cdot %s \\cdot %s = %s$ bộ ba.' % (k, k, k, k, n_omega))
    sol_2_s = ('Sai. Số phần tử của không gian mẫu là $%s^3 = %s$ phần tử.' % (k, n_omega))
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]

    # Ý 3: Ba chữ số đôi một khác nhau
    cnt_diff = k * (k - 1) * (k - 2)
    wrong_diff = k * (k - 1)
    st_3_d = '\\True ' + ('Số kết quả trong không gian mẫu mà ba chữ số trên ba vòng đôi một khác nhau là $%s$' % cnt_diff)
    st_3_s = ('Số kết quả trong không gian mẫu mà ba chữ số trên ba vòng đôi một khác nhau là $%s$' % wrong_diff)
    sol_3_d = ('Đúng. Chọn vòng $1$ có $%s$ cách, vòng $2$ có $%s$ cách, vòng $3$ có $%s$ cách nên có $%s \\cdot %s \\cdot %s = %s$ kết quả.' % (k, k - 1, k - 2, k, k - 1, k - 2, cnt_diff))
    sol_3_s = ('Sai. Có $%s \\cdot %s \\cdot %s = %s$ bộ ba chữ số đôi một khác nhau.' % (k, k - 1, k - 2, cnt_diff))
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]

    # Ý 4: Tổng ba chữ số bằng S
    target_sum = random.choice([5, 6])
    sum_tuples = [t for t in omega if sum(t) == target_sum]
    cnt_sum = len(sum_tuples)
    wrong_sum = cnt_sum - 3 if cnt_sum > 4 else cnt_sum + 3
    sum_list_str = '; '.join('(%s, %s, %s)' % t for t in sum_tuples)
    st_4_d = '\\True ' + ('Số kết quả trong không gian mẫu mà tổng ba chữ số bằng $%s$ là $%s$' % (target_sum, cnt_sum))
    st_4_s = ('Số kết quả trong không gian mẫu mà tổng ba chữ số bằng $%s$ là $%s$' % (target_sum, wrong_sum))
    sol_4_d = ('Đúng. Các kết quả thỏa mãn $a + b + c = %s$ gồm: $%s$, tổng cộng có $%s$ kết quả.' % (target_sum, sum_list_str, cnt_sum))
    sol_4_s = ('Sai. Liệt kê các bộ có tổng bằng $%s$: $%s$, có đúng $%s$ kết quả.' % (target_sum, sum_list_str, cnt_sum))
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

    combined = [c1, c2, c3, c4]
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers[0]) + '}\n' +
               '{' + str(shuffled_answers[1]) + '}\n' +
               '{' + str(shuffled_answers[2]) + '}\n' +
               '{' + str(shuffled_answers[3]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions[0]) + '\n' +
               '\\item ' + str(shuffled_solutions[1]) + '\n' +
               '\\item ' + str(shuffled_solutions[2]) + '\n' +
               '\\item ' + str(shuffled_solutions[3]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
