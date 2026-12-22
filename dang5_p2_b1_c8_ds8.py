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


def bt_dang5_p2_b1_c8_ds8(self):
    # Dạng 5: Gieo đồng thời hai đồng xu cân đối và đồng chất
    outcomes = ['SS', 'SN', 'NS', 'NN']

    noidungcauhoi = (
        'Gieo đồng thời hai đồng xu cân đối và đồng chất (mỗi đồng xu có một mặt sấp kí hiệu là $S$ và một mặt ngửa kí hiệu là $N$). Quan sát mặt xuất hiện của cả hai đồng xu.'
        % ()
    )

    # Nhận biết
    nb_mode = random.choice(['list', 'count'])
    if nb_mode == 'list':
        nb_da_1_d = '\\True Các kết quả có thể của thực nghiệm này là $SS; SN; NS; NN$'
        nb_da_1_s = 'Các kết quả có thể của thực nghiệm này là $SS; SN; NN$'
        loigiai_nb_1 = 'Khi gieo hai đồng xu, có $4$ kết quả có thể phân biệt theo thứ tự đồng xu thứ nhất và thứ hai là: $SS; SN; NS; NN$.'
    else:
        nb_da_1_d = '\\True Số kết quả có thể xảy ra của thực nghiệm này là $4$'
        nb_da_1_s = 'Số kết quả có thể xảy ra của thực nghiệm này là $3$'
        loigiai_nb_1 = 'Khi gieo hai đồng xu, có $4$ kết quả có thể là $SS; SN; NS; NN$.'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    # Thông hiểu
    ten_mat, ki_hieu = random.choice([('ngửa', 'N'), ('sấp', 'S')])
    th_cond = random.choice(['at_least_1', 'exact_1', 'at_most_2'])
    if th_cond == 'at_least_1':
        fav_th = [o for o in outcomes if o.count(ki_hieu) >= 1]
        th_text = 'Có ít nhất một đồng xu xuất hiện mặt %s' % ten_mat
        n_th_wrong = 2
    elif th_cond == 'exact_1':
        fav_th = [o for o in outcomes if o.count(ki_hieu) == 1]
        th_text = 'Có đúng một đồng xu xuất hiện mặt %s' % ten_mat
        n_th_wrong = 3
    else:
        fav_th = list(outcomes)
        th_text = 'Có không quá $2$ đồng xu xuất hiện mặt %s' % ten_mat
        n_th_wrong = 2
    n_th = len(fav_th)
    th_da_1_d = '\\True Có $%s$ kết quả thuận lợi cho biến cố \\textit{``%s\'\'}' % (n_th, th_text)
    th_da_1_s = 'Có $%s$ kết quả thuận lợi cho biến cố \\textit{``%s\'\'}' % (n_th_wrong, th_text)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = 'Các kết quả thuận lợi là $%s$. Vậy có $%s$ kết quả thuận lợi.' % ('; '.join(fav_th), n_th)

    # Vận dụng 1
    vd_cond = random.choice(['same', 'diff', 'both_S', 'both_N'])
    if vd_cond == 'same':
        fav_vd = ['SS', 'NN']
        vd_text = 'Hai đồng xu xuất hiện hai mặt giống nhau'
        n_vd_wrong = 1
    elif vd_cond == 'diff':
        fav_vd = ['SN', 'NS']
        vd_text = 'Hai đồng xu xuất hiện hai mặt khác nhau'
        n_vd_wrong = 1
    elif vd_cond == 'both_S':
        fav_vd = ['SS']
        vd_text = 'Cả hai đồng xu đều xuất hiện mặt sấp'
        n_vd_wrong = 2
    else:
        fav_vd = ['NN']
        vd_text = 'Cả hai đồng xu đều xuất hiện mặt ngửa'
        n_vd_wrong = 2
    n_vd = len(fav_vd)
    vd_da_1_d = '\\True Biến cố \\textit{``%s\'\'} có $%s$ kết quả thuận lợi' % (vd_text, n_vd)
    vd_da_1_s = 'Biến cố \\textit{``%s\'\'} có $%s$ kết quả thuận lợi' % (vd_text, n_vd_wrong)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = 'Biến cố \\textit{``%s\'\'} gồm $%s$ kết quả thuận lợi là $%s$.' % (vd_text, n_vd, '; '.join(fav_vd))

    # Vận dụng 2
    pos_label, pos_idx = random.choice([('thứ nhất', 0), ('thứ hai', 1)])
    ten_m1, ki_m1 = random.choice([('sấp', 'S'), ('ngửa', 'N')])
    fav_vdc = [o for o in outcomes if o[pos_idx] == ki_m1]
    vdc_da_1_d = '\\True Số kết quả thuận lợi cho biến cố \\textit{``Đồng xu %s xuất hiện mặt %s\'\'} là $2$' % (pos_label, ten_m1)
    vdc_da_1_s = 'Số kết quả thuận lợi cho biến cố \\textit{``Đồng xu %s xuất hiện mặt %s\'\'} là $1$' % (pos_label, ten_m1)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = 'Đồng xu %s xuất hiện mặt %s gồm $2$ kết quả thuận lợi là %s.' % (pos_label, ten_m1, ' và '.join(['$' + x_f + '$' for x_f in fav_vdc]))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(nb_da_1) + '}\n'
               '{' + str(th_da_1) + '}\n'
               '{' + str(vd_da_1) + '}\n'
               '{' + str(vdc_da_1) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(loigiai_nb_1) + '\n'
               '\\item ' + str(loigiai_th_1) + '\n'
               '\\item ' + str(loigiai_vd_1) + '\n'
               '\\item ' + str(loigiai_vdc_1) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
