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


def bt_dang7_p2_b1_c8_ds9(self):
    n_stu = random.choice([3, 4, 5])
    students = ['An', 'Bình', 'Chi', 'Dũng', 'Hà'][:n_stu]
    stu_str = ', '.join(students)
    s1, s2 = random.sample(students, 2)
    seat_first = random.choice([1, 2])
    stu_d = random.choice(students)
    seat_d = random.randint(1, n_stu)

    total = factorial(n_stu)
    wrong_total = n_stu * n_stu
    prod_total = ' \\cdot '.join(str(i) for i in range(n_stu, 0, -1))
    fixed_ways = factorial(n_stu - 1)
    wrong_fixed = total // 2
    prod_fixed = ' \\cdot '.join(str(i) for i in range(n_stu - 1, 0, -1))

    noidungcauhoi = (
        'Xếp ngẫu nhiên $%s$ học sinh %s ngồi vào một hàng ngang gồm $%s$ chiếc ghế được đánh số từ $1$ đến $%s$.'
        % (n_stu, stu_str, n_stu, n_stu)
    )
    # Ý 1
    st_1_d = '\\True Mỗi kết quả của phép thử là một cách sắp xếp thứ tự $%s$ bạn vào $%s$ ghế' % (n_stu, n_stu)
    st_1_s = 'Hai cách xếp đổi chỗ %s và %s cho nhau được tính là một kết quả duy nhất' % (s1, s2)
    sol_1_d = 'Đúng. Ghế được đánh số từ $1$ đến $%s$ nên mỗi hoán vị của $%s$ học sinh là một kết quả phân biệt.' % (n_stu, n_stu)
    sol_1_s = 'Sai. Đổi chỗ hai học sinh %s và %s tạo ra một cách xếp ghế mới nên là hai kết quả khác nhau.' % (s1, s2)
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]
    # Ý 2
    if seat_first == 1:
        st_2_d = '\\True Ghế số $1$ có $%s$ cách chọn học sinh ngồi, ghế số $2$ có $%s$ cách chọn học sinh ngồi' % (n_stu, n_stu - 1)
        st_2_s = 'Ghế số $1$ và ghế số $2$ đều có $%s$ cách chọn học sinh ngồi' % n_stu
        sol_2_d = 'Đúng. Sau khi xếp $1$ bạn vào ghế số $1$ thì chỉ còn $%s$ bạn để xếp vào ghế số $2$.' % (n_stu - 1)
        sol_2_s = 'Sai. Mỗi ghế chỉ xếp một bạn nên sau khi chọn ghế số $1$ chỉ còn $%s$ bạn cho ghế số $2$.' % (n_stu - 1)
    else:
        st_2_d = '\\True Sau khi đã xếp học sinh ngồi vào ghế số $1$, ghế số $2$ có $%s$ cách chọn và ghế số $3$ có $%s$ cách chọn' % (n_stu - 1, n_stu - 2)
        st_2_s = 'Sau khi đã xếp học sinh ngồi vào ghế số $1$, ghế số $2$ và ghế số $3$ đều có $%s$ cách chọn' % (n_stu - 1)
        sol_2_d = 'Đúng. Sau khi xếp ghế số $1$ còn $%s$ bạn cho ghế số $2$, và sau khi xếp tiếp ghế số $2$ còn $%s$ bạn cho ghế số $3$.' % (n_stu - 1, n_stu - 2)
        sol_2_s = 'Sai. Mỗi ghế chỉ xếp một bạn nên sau khi chọn ghế số $2$ chỉ còn $%s$ bạn cho ghế số $3$.' % (n_stu - 2)
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]
    # Ý 3
    st_3_d = '\\True Không gian mẫu của phép thử có $%s$ phần tử' % total
    st_3_s = 'Không gian mẫu của phép thử có $%s$ phần tử' % wrong_total
    sol_3_d = 'Đúng. Số cách xếp $%s$ bạn vào $%s$ ghế là $%s = %s$ phần tử.' % (n_stu, n_stu, prod_total, total)
    sol_3_s = 'Sai. Số phần tử của không gian mẫu là $%s = %s$.' % (prod_total, total)
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]
    # Ý 4
    st_4_d = '\\True Số kết quả mà bạn %s ngồi ở ghế số $%s$ là $%s$' % (stu_d, seat_d, fixed_ways)
    st_4_s = 'Số kết quả mà bạn %s ngồi ở ghế số $%s$ là $%s$' % (stu_d, seat_d, wrong_fixed)
    sol_4_d = 'Đúng. Khi cố định %s ở ghế số $%s$, còn $%s$ bạn còn lại xếp vào $%s$ ghế còn lại có $%s = %s$ cách.' % (stu_d, seat_d, n_stu - 1, n_stu - 1, prod_fixed, fixed_ways)
    sol_4_s = 'Sai. Khi %s ngồi ghế số $%s$, $%s$ bạn còn lại xếp vào $%s$ ghế có $%s = %s$ cách.' % (stu_d, seat_d, n_stu - 1, n_stu - 1, prod_fixed, fixed_ways)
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
