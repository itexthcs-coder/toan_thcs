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


def bt_dang20_p2_b3_c1_ds7(self):
    # Dạng 20: Ứng dụng Tài chính cá nhân & Lãi kép
    P_val = random.choice([50, 100])
    # Lãi suất 6%/năm cố định với P = 50 hoặc 100 để số liệu đẹp, chuẩn Decimal
    t1 = Decimal(str(P_val)) * Decimal('1.06')
    t2 = Decimal(str(P_val)) * (Decimal('1.06') ** 2)
    t3 = Decimal(str(P_val)) * (Decimal('1.06') ** 3)
    lai3 = (t3 - Decimal(str(P_val))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    t1_str = str(t1.normalize()).replace('.', ',')
    t2_str = str(t2.normalize()).replace('.', ',')
    lai3_str = str(lai3).replace('.', ',')
    nguong_lai = 10 if P_val == 50 else 20

    noidungcauhoi = ('''Bác Nam gửi tiết kiệm vào ngân hàng số tiền gốc ban đầu là $P = %s\\text{ triệu đồng}$ với lãi suất cố định $6\\%%/\\text{năm}$ theo thể thức lãi kép (tiền lãi năm trước được nhập vào gốc để tính lãi cho năm sau). Tổng số tiền cả gốc lẫn lãi sau $n$ năm được tính theo công thức $T = P \\cdot (1 + 0,06)^n$. Xét tính đúng sai của các khẳng định sau:'''
                     % P_val)

    # Mệnh đề a
    nb_da_1_d = '\\True Hệ số tăng trưởng mỗi năm $1 + 0,06$ viết dưới dạng phân số tối giản là $\\dfrac{53}{50}$'
    nb_da_1_s = 'Hệ số tăng trưởng mỗi năm $1 + 0,06$ viết dưới dạng phân số tối giản là $\\dfrac{56}{50}$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Ta có $1 + 0,06 = 1,06 = \\dfrac{106}{100} = \\dfrac{53}{50}$.''')
    list_nb_2 = [loigiai_nb_1]

    # Mệnh đề b
    th_da_1_d = '\\True Sau $1\\text{ năm}$, tổng số tiền bác Nam nhận được là $%s \\cdot (1,06)^1 = %s\\text{ triệu đồng}$' % (P_val, t1_str)
    th_da_1_s = 'Sau $1\\text{ năm}$, tổng số tiền bác Nam nhận được là $%s\\text{ triệu đồng}$' % (P_val + 6)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Thay $n = 1$ vào công thức: $T = %s \\cdot (1,06)^1 = %s\\text{ triệu đồng}$.'''
                    % (P_val, t1_str))
    list_th_2 = [loigiai_th_1]

    # Mệnh đề c
    vd_da_1_d = '\\True Sau $2\\text{ năm}$, tổng số tiền bác Nam nhận được là $%s \\cdot (1,06)^2 = %s\\text{ triệu đồng}$' % (P_val, t2_str)
    vd_da_1_s = 'Sau $2\\text{ năm}$, tổng số tiền bác Nam nhận được là $%s \\cdot 2 \\cdot 1,06\\text{ triệu đồng}$' % P_val
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Thay $n = 2$ vào công thức: $T = %s \\cdot (1,06)^2 = %s \\cdot 1,1236 = %s\\text{ triệu đồng}$.'''
                    % (P_val, P_val, t2_str))
    list_vd_2 = [loigiai_vd_1]

    # Mệnh đề d
    vdc_da_1_d = '\\True Sau $3\\text{ năm}$, số tiền lãi bác Nam thu được ít hơn $%s\\text{ triệu đồng}$ (biết $(1,06)^3 = 1,191016$)' % nguong_lai
    vdc_da_1_s = 'Sau $3\\text{ năm}$, số tiền lãi bác Nam thu được nhiều hơn $%s\\text{ triệu đồng}$ (biết $(1,06)^3 = 1,191016$)' % nguong_lai
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Sau $3\\text{ năm}$, tổng số tiền là $%s \\cdot 1,191016$, tiền lãi làm tròn đến chữ số thập phân thứ hai là $%s\\text{ triệu đồng} < %s\\text{ triệu đồng}$.'''
                     % (P_val, lai3_str, nguong_lai))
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
               '\\item ' + str(shuffled_solutions_nb[0]) + '\\\\*\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\\\\*\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\\\\*\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
