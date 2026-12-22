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


def bt_dang16_p2_b1_c8_ds9(self):
    n = random.choice([5, 6, 7, 8, 9])
    n_omega = n * (n - 1) // 2
    wrong_omega = n * (n - 1)
    focus_name = random.choice(['An', 'Bình'])
    other_name = 'Bình' if focus_name == 'An' else 'An'

    noidungcauhoi = (
        'Một nhóm học sinh tình nguyện gồm $%s$ bạn (trong đó có bạn An và bạn Bình) cùng tham gia một chiến dịch. '
        'Nhóm trưởng chọn ngẫu nhiên $2$ bạn từ $%s$ bạn này để đi tiền trạm.'
    ) % (n, n)

    # Ý 1: Không phân biệt thứ tự
    st_1_d = '\\True ' + ('Vì chọn đồng thời $2$ bạn đi tiền trạm nên việc chọn An và Bình giống với việc chọn Bình và An')
    st_1_s = ('Vì chọn $2$ bạn nên cặp (An, Bình) và cặp (Bình, An) là hai kết quả khác nhau')
    sol_1_d = ('Đúng. Hai bạn được chọn cùng thực hiện một nhiệm vụ chung nên không phân biệt thứ tự trước sau.')
    sol_1_s = ('Sai. Chọn một nhóm $2$ người không phân biệt vai trò thì không tính thứ tự.')
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]

    # Ý 2: Kích thước không gian mẫu
    st_2_d = '\\True ' + ('Không gian mẫu của phép thử có $%s$ phần tử' % n_omega)
    st_2_s = ('Không gian mẫu của phép thử có $%s$ phần tử' % wrong_omega)
    sol_2_d = ('Đúng. Số cách chọn $2$ bạn từ $%s$ bạn không phân biệt thứ tự là $\\dfrac{%s \\cdot %s}{2} = %s$ phần tử.' % (n, n, n - 1, n_omega))
    sol_2_s = ('Sai. Do không phân biệt thứ tự nên số phần tử của không gian mẫu là $\\dfrac{%s \\cdot %s}{2} = %s$.' % (n, n - 1, n_omega))
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]

    # Ý 3: Số kết quả bạn An (hoặc Bình) được chọn
    cnt_focus = n - 1
    wrong_focus = n
    st_3_d = '\\True ' + ('Số kết quả trong không gian mẫu mà bạn %s được chọn đi tiền trạm là $%s$' % (focus_name, cnt_focus))
    st_3_s = ('Số kết quả trong không gian mẫu mà bạn %s được chọn đi tiền trạm là $%s$' % (focus_name, wrong_focus))
    sol_3_d = ('Đúng. Nếu %s chắc chắn được chọn thì bạn còn lại được chọn từ $%s$ bạn khác nên có $%s$ kết quả.' % (focus_name, n - 1, cnt_focus))
    sol_3_s = ('Sai. Bạn %s ghép cặp được với $%s$ bạn còn lại nên có $%s$ kết quả.' % (focus_name, n - 1, cnt_focus))
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]

    # Ý 4: Cả An và Bình đều không được chọn (hoặc có ít nhất 1 trong 2)
    rem = n - 2
    cnt_none = rem * (rem - 1) // 2
    wrong_none = rem * (rem - 1)
    if wrong_none == cnt_none:
        wrong_none = cnt_none + 2
    st_4_d = '\\True ' + ('Số kết quả trong không gian mẫu mà cả %s và %s đều không được chọn là $%s$' % (focus_name, other_name, cnt_none))
    st_4_s = ('Số kết quả trong không gian mẫu mà cả %s và %s đều không được chọn là $%s$' % (focus_name, other_name, wrong_none))
    sol_4_d = ('Đúng. Khi loại %s và %s, ta chọn $2$ bạn từ $%s$ bạn còn lại nên có $\\dfrac{%s \\cdot %s}{2} = %s$ kết quả.' % (focus_name, other_name, rem, rem, rem - 1, cnt_none))
    sol_4_s = ('Sai. Số cách chọn $2$ bạn từ $%s$ bạn còn lại là $\\dfrac{%s \\cdot %s}{2} = %s$.' % (rem, rem, rem - 1, cnt_none))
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
