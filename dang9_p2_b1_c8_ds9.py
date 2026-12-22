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


def bt_dang9_p2_b1_c8_ds9(self):
    n_nam = random.choice([2, 3, 4])
    n_nu = random.choice([2, 3, 4])
    total_mem = n_nam + n_nu
    nam_names = ['Hùng', 'Dũng', 'Tuấn', 'Minh'][:n_nam]
    nu_names = ['Lan', 'Mai', 'Hoa', 'Ngọc'][:n_nu]
    nam_str = ', '.join(nam_names)
    nu_str = ', '.join(nu_names)

    n_omega = total_mem * (total_mem - 1)
    n_omega_wrong = n_omega // 2

    same_sex = random.choice(['nam', 'nữ'])
    if same_sex == 'nam':
        n_same_grp = n_nam
        same_names_str = ' hoặc '.join(nam_names)
    else:
        n_same_grp = n_nu
        same_names_str = ' hoặc '.join(nu_names)
    n_same = n_same_grp * (n_same_grp - 1)
    n_same_wrong = n_same_grp * n_same_grp

    cap_sex, vice_sex = random.choice([('nữ', 'nam'), ('nam', 'nữ')])
    n_cap = n_nu if cap_sex == 'nữ' else n_nam
    n_vice = n_nam if vice_sex == 'nam' else n_nu
    cap_str = nu_str if cap_sex == 'nữ' else nam_str
    vice_str = nam_str if vice_sex == 'nam' else nu_str
    n_mixed = n_cap * n_vice
    n_mixed_wrong = n_mixed // 2

    noidungcauhoi = (
        'Một câu lạc bộ cờ vua có $%s$ thành viên gồm $%s$ nam (%s) và $%s$ nữ (%s). Ban chủ nhiệm chọn ngẫu nhiên $1$ đội trưởng và $1$ đội phó từ $%s$ thành viên này (mỗi người chỉ giữ tối đa một chức vụ).'
        % (total_mem, n_nam, nam_str, n_nu, nu_str, total_mem)
    )
    # Ý 1
    st_1_d = '\\True Phép thử này tương tự bài toán rút lần lượt $2$ lá phiếu từ $%s$ lá phiếu không hoàn lại' % total_mem
    st_1_s = 'Phép thử này tương tự bài toán rút lần lượt $2$ lá phiếu từ $%s$ lá phiếu có hoàn lại' % total_mem
    sol_1_d = 'Đúng. Một người đã làm đội trưởng thì không thể kiêm nhiệm đội phó nên không có phần tử trùng lặp.'
    sol_1_s = 'Sai. Vì mỗi người chỉ giữ tối đa một chức vụ nên người làm đội trưởng không thể làm đội phó.'
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]
    # Ý 2
    st_2_d = '\\True Không gian mẫu của phép thử có $%s$ phần tử' % n_omega
    st_2_s = 'Không gian mẫu của phép thử có $%s$ phần tử' % n_omega_wrong
    sol_2_d = 'Đúng. Có $%s$ cách chọn đội trưởng và $%s$ cách chọn đội phó nên không gian mẫu có $%s \\cdot %s = %s$ phần tử.' % (total_mem, total_mem - 1, total_mem, total_mem - 1, n_omega)
    sol_2_s = 'Sai. Hai chức vụ đội trưởng và đội phó khác nhau nên số phần tử là $%s \\cdot %s = %s$.' % (total_mem, total_mem - 1, n_omega)
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]
    # Ý 3
    st_3_d = '\\True Số kết quả mà cả đội trưởng và đội phó đều là %s bằng $%s$' % (same_sex, n_same)
    st_3_s = 'Số kết quả mà cả đội trưởng và đội phó đều là %s bằng $%s$' % (same_sex, n_same_wrong)
    sol_3_d = 'Đúng. Có $%s$ cách chọn đội trưởng %s (%s) và $%s$ cách chọn đội phó %s còn lại nên có $%s \\cdot %s = %s$ kết quả.' % (n_same_grp, same_sex, same_names_str, n_same_grp - 1, same_sex, n_same_grp, n_same_grp - 1, n_same)
    sol_3_s = 'Sai. Số kết quả cả hai đều là %s là $%s \\cdot %s = %s$.' % (same_sex, n_same_grp, n_same_grp - 1, n_same)
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]
    # Ý 4
    st_4_d = '\\True Số kết quả mà đội trưởng là %s và đội phó là %s bằng $%s$' % (cap_sex, vice_sex, n_mixed)
    st_4_s = 'Số kết quả mà đội trưởng là %s và đội phó là %s bằng $%s$' % (cap_sex, vice_sex, n_mixed_wrong)
    sol_4_d = 'Đúng. Có $%s$ cách chọn đội trưởng %s (%s) và $%s$ cách chọn đội phó %s (%s) nên có $%s \\cdot %s = %s$ kết quả.' % (n_cap, cap_sex, cap_str, n_vice, vice_sex, vice_str, n_cap, n_vice, n_mixed)
    sol_4_s = 'Sai. Có $%s \\cdot %s = %s$ kết quả thỏa mãn.' % (n_cap, n_vice, n_mixed)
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
