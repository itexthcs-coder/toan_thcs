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


def bt_dang15_p2_b1_c8_ds9(self):
    n = random.choice([4, 5, 6])
    cells = list(range(1, n + 1))
    cells_str = '; '.join(str(c) for c in cells)
    omega = [(a, b) for a in cells for b in cells]
    n_omega = len(omega)
    wrong_omega = n * (n - 1)
    shape_desc = 'hình vuông' if n == 4 else 'hình chữ nhật'

    noidungcauhoi = (
        'Một tấm bìa %s được chia làm $%s$ ô bằng nhau ghi các số $%s$. '
        'Một bạn tung một đồng xu nhỏ rơi ngẫu nhiên vào một trong $%s$ ô đó hai lần liên tiếp và quan sát số ghi trên ô đồng xu rơi vào ở mỗi lần.'
    ) % (shape_desc, n, cells_str, n)

    # Ý 1: Kích thước không gian mẫu
    st_1_d = '\\True ' + ('Không gian mẫu của phép thử có $%s$ phần tử' % n_omega)
    st_1_s = ('Không gian mẫu của phép thử có $%s$ phần tử' % wrong_omega)
    sol_1_d = ('Đúng. Lần $1$ đồng xu có thể rơi vào $1$ trong $%s$ ô, lần $2$ cũng có thể rơi vào $1$ trong $%s$ ô nên có $%s \\cdot %s = %s$ phần tử.' % (n, n, n, n, n_omega))
    sol_1_s = ('Sai. Lần tung thứ hai đồng xu vẫn có thể rơi lại vào ô của lần thứ nhất nên có $%s \\cdot %s = %s$ phần tử.' % (n, n, n_omega))
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]

    # Ý 2: Tổng hai số bằng S
    target_sum = random.choice([n, n + 1])
    sum_pairs = [(a, b) for a, b in omega if a + b == target_sum]
    cnt_sum = len(sum_pairs)
    wrong_sum = max(1, cnt_sum - 2) if cnt_sum > 2 else cnt_sum + 2
    sum_str = '; '.join('(%s, %s)' % (a, b) for a, b in sum_pairs)
    st_2_d = '\\True ' + ('Số kết quả mà tổng hai số ghi trên hai ô đồng xu rơi vào bằng $%s$ là $%s$' % (target_sum, cnt_sum))
    st_2_s = ('Số kết quả mà tổng hai số ghi trên hai ô đồng xu rơi vào bằng $%s$ là $%s$' % (target_sum, wrong_sum))
    sol_2_d = ('Đúng. Các cặp $(a, b)$ có $a + b = %s$ là $%s$, gồm $%s$ kết quả.' % (target_sum, sum_str, cnt_sum))
    sol_2_s = ('Sai. Vì tung hai lần liên tiếp nên có $%s$ kết quả: $%s$.' % (cnt_sum, sum_str))
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]

    # Ý 3: Tích hai số là lẻ hoặc chẵn
    odd_cells = [x for x in cells if x % 2 == 1]
    k_odd = len(odd_cells)
    prod_mode = random.choice(['lẻ', 'chẵn'])
    if prod_mode == 'lẻ':
        prod_pairs = [(a, b) for a, b in omega if (a * b) % 2 == 1]
        cnt_prod = len(prod_pairs)
        wrong_prod = cnt_prod + 4 if cnt_prod + 4 <= n_omega else cnt_prod - 2
        odd_str = '; '.join(str(x) for x in odd_cells)
        sol_prod = 'Tích hai số là số lẻ khi cả hai lần đều rơi vào ô số lẻ ($%s$), do đó có $%s \\cdot %s = %s$ kết quả.' % (odd_str, k_odd, k_odd, cnt_prod)
    else:
        prod_pairs = [(a, b) for a, b in omega if (a * b) % 2 == 0]
        cnt_prod = len(prod_pairs)
        wrong_prod = cnt_prod - 4 if cnt_prod > 4 else cnt_prod + 2
        odd_cnt = k_odd * k_odd
        sol_prod = 'Chỉ có $%s \\cdot %s = %s$ cặp mà cả hai số đều lẻ (tích lẻ) nên số kết quả có tích chẵn là $%s - %s = %s$.' % (k_odd, k_odd, odd_cnt, n_omega, odd_cnt, cnt_prod)

    st_3_d = '\\True ' + ('Số kết quả mà tích hai số ghi trên hai ô là một số %s bằng $%s$' % (prod_mode, cnt_prod))
    st_3_s = ('Số kết quả mà tích hai số ghi trên hai ô là một số %s bằng $%s$' % (prod_mode, wrong_prod))
    sol_3_d = ('Đúng. %s' % sol_prod)
    sol_3_s = ('Sai. %s' % sol_prod)
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]

    # Ý 4: Hiệu hai số hơn kém nhau d đơn vị
    diff_d = random.choice([1, 2])
    diff_pairs = [(a, b) for a, b in omega if abs(a - b) == diff_d]
    cnt_diff = len(diff_pairs)
    wrong_diff = cnt_diff // 2 if cnt_diff % 2 == 0 else cnt_diff + 2
    if wrong_diff == cnt_diff:
        wrong_diff = cnt_diff + 2
    diff_str = '; '.join('(%s, %s)' % (a, b) for a, b in diff_pairs)
    st_4_d = '\\True ' + ('Số kết quả mà hai lần đồng xu rơi vào hai ô có số hiệu hơn kém nhau $%s$ đơn vị là $%s$' % (diff_d, cnt_diff))
    st_4_s = ('Số kết quả mà hai lần đồng xu rơi vào hai ô có số hiệu hơn kém nhau $%s$ đơn vị là $%s$' % (diff_d, wrong_diff))
    sol_4_d = ('Đúng. Các cặp có $|a - b| = %s$ là $%s$, gồm $%s$ kết quả.' % (diff_d, diff_str, cnt_diff))
    sol_4_s = ('Sai. Các cặp có $|a - b| = %s$ gồm $%s$ kết quả là $%s$.' % (diff_d, cnt_diff, diff_str))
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
