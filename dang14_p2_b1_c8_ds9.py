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


def bt_dang14_p2_b1_c8_ds9(self):
    allele_pairs = [
        ('A', 'a', 'B', 'b'),
        ('D', 'd', 'E', 'e'),
        ('M', 'm', 'N', 'n'),
        ('P', 'p', 'Q', 'q')
    ]
    A, a, B, b = random.choice(allele_pairs)
    g1_list = [A + A, A + a, a + A, a + a]
    g2_list = [B + B, B + b, b + B, b + b]
    g1_str = '; '.join(g1_list)
    g1_short = '; '.join([A + A, A + a, a + a])

    noidungcauhoi = (
        'Ở một loài thực vật, xét hai cặp gene phân li độc lập quy định hai tính trạng khác nhau: '
        'cặp gene thứ nhất có $2$ allele $%s, %s$; cặp gene thứ hai có $2$ allele $%s, %s$. '
        'Thực hiện phép thử cho lai giữa cây bố có kiểu gene $(%s%s, %s%s)$ với cây mẹ có kiểu gene $(%s%s, %s%s)$. '
        'Cây con nhận ngẫu nhiên $1$ gene từ bố và $1$ gene từ mẹ ở mỗi cặp.'
    ) % (A, a, B, b, A, a, B, b, A, a, B, b)

    # Ý 1: Không gian mẫu cặp thứ nhất
    st_1_d = '\\True ' + ('Ở cặp tính trạng thứ nhất, không gian mẫu về tổ hợp gene nhận từ bố và mẹ có $4$ kết quả là $%s$' % g1_str)
    st_1_s = ('Ở cặp tính trạng thứ nhất, không gian mẫu về tổ hợp gene nhận từ bố và mẹ chỉ có $3$ kết quả là $%s$' % g1_short)
    sol_1_d = ('Đúng. Xét theo nguồn gốc giao tử (bố trước, mẹ sau), $%s%s$ (bố cho $%s$, mẹ cho $%s$) và $%s%s$ (bố cho $%s$, mẹ cho $%s$) là hai kết quả phân biệt.' % (A, a, A, a, a, A, a, A))
    sol_1_s = ('Sai. Trong phép thử lai tạo, kết quả $%s%s$ và $%s%s$ có nguồn gốc giao tử khác nhau nên là $4$ phần tử.' % (A, a, a, A))
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]

    # Ý 2: Tổng số phần tử không gian mẫu
    wrong_total = random.choice([8, 9, 12])
    st_2_d = '\\True ' + ('Không gian mẫu của phép lai hai tính trạng trên có tất cả $16$ phần tử')
    st_2_s = ('Không gian mẫu của phép lai hai tính trạng trên có tất cả $%s$ phần tử' % wrong_total)
    sol_2_d = ('Đúng. Cặp gene thứ nhất có $4$ tổ hợp và cặp gene thứ hai có $4$ tổ hợp nên không gian mẫu có $4 \\cdot 4 = 16$ phần tử.')
    sol_2_s = ('Sai. Lập bảng hai chiều $4 \\times 4$, không gian mẫu có $4 \\cdot 4 = 16$ phần tử.')
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]

    # Ý 3: Số kết quả cho kiểu gene cụ thể
    geno_cases = [
        ('đồng hợp lặn ở cả hai cặp tính trạng $(%s%s, %s%s)$' % (a, a, b, b), 1, 4,
         'Cây con chỉ có $(%s%s, %s%s)$ khi cả bố và mẹ đều truyền giao tử $%s$ và $%s$, nên chỉ có duy nhất $1$ kết quả.' % (a, a, b, b, a, b)),
        ('đồng hợp trội ở cả hai cặp tính trạng $(%s%s, %s%s)$' % (A, A, B, B), 1, 4,
         'Cây con chỉ có $(%s%s, %s%s)$ khi cả bố và mẹ đều truyền giao tử $%s$ và $%s$, nên chỉ có duy nhất $1$ kết quả.' % (A, A, B, B, A, B)),
        ('đồng hợp ở cả hai cặp tính trạng' , 4, 2,
         'Cặp thứ nhất đồng hợp có $2$ kết quả ($%s%s; %s%s$), cặp thứ hai đồng hợp có $2$ kết quả ($%s%s; %s%s$) nên có $2 \\cdot 2 = 4$ kết quả.' % (A, A, a, a, B, B, b, b)),
        ('dị hợp ở cặp thứ nhất và đồng hợp lặn ở cặp thứ hai', 2, 4,
         'Cặp thứ nhất dị hợp có $2$ kết quả ($%s%s; %s%s$), cặp thứ hai đồng hợp lặn ($%s%s$) có $1$ kết quả nên có $2 \\cdot 1 = 2$ kết quả.' % (A, a, a, A, b, b))
    ]
    g_desc, g_true_cnt, g_false_cnt, g_sol_reason = random.choice(geno_cases)
    st_3_d = '\\True ' + ('Số kết quả trong không gian mẫu mà cây con có kiểu gene %s là $%s$' % (g_desc, g_true_cnt))
    st_3_s = ('Số kết quả trong không gian mẫu mà cây con có kiểu gene %s là $%s$' % (g_desc, g_false_cnt))
    sol_3_d = ('Đúng. %s' % g_sol_reason)
    sol_3_s = ('Sai. %s' % g_sol_reason)
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]

    # Ý 4: Allele trội / lặn
    dom_cases = [
        ('mang ít nhất một allele trội $%s$ ở cặp thứ nhất' % A, 12, 8,
         'Có $3$ tổ hợp ở cặp thứ nhất chứa $%s$ ($%s%s; %s%s; %s%s$) kết hợp với $4$ tổ hợp ở cặp thứ hai nên có $3 \\cdot 4 = 12$ kết quả.' % (A, A, A, A, a, a, A)),
        ('mang ít nhất một allele trội ở cả hai cặp tính trạng', 9, 12,
         'Mỗi cặp có $3$ tổ hợp chứa ít nhất một allele trội nên số kết quả là $3 \\cdot 3 = 9$.'),
        ('mang ít nhất một allele lặn $%s$ ở cặp thứ hai' % b, 12, 6,
         'Có $3$ tổ hợp ở cặp thứ hai chứa $%s$ ($%s%s; %s%s; %s%s$) kết hợp với $4$ tổ hợp ở cặp thứ nhất nên có $4 \\cdot 3 = 12$ kết quả.' % (b, B, b, b, B, b, b))
    ]
    d_desc, d_true_cnt, d_false_cnt, d_sol_reason = random.choice(dom_cases)
    st_4_d = '\\True ' + ('Số kết quả trong không gian mẫu mà cây con %s là $%s$' % (d_desc, d_true_cnt))
    st_4_s = ('Số kết quả trong không gian mẫu mà cây con %s là $%s$' % (d_desc, d_false_cnt))
    sol_4_d = ('Đúng. %s' % d_sol_reason)
    sol_4_s = ('Sai. %s' % d_sol_reason)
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
