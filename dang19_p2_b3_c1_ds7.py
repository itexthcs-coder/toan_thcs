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


def bt_dang19_p2_b3_c1_ds7(self):
    # Dạng 19: Ứng dụng Sinh học & Sự phân chia tế bào
    exp_init = random.choice([2, 3, 4])
    phut = random.choice([15, 20, 30])
    lan_1h = 60 // phut
    lan_2h = 2 * lan_1h
    ti_so = 2 ** (lan_2h - lan_1h)

    noidungcauhoi = ('''Một loại vi khuẩn trong phòng thí nghiệm cứ sau mỗi $%s\\text{ phút}$ lại tự nhân đôi một lần (từ $1$ tế bào tách thành $2$ tế bào). Ban đầu tại thời điểm $8\\text{ giờ sáng}$, người ta cấy vào môi trường nuôi cấy $10^%s$ tế bào vi khuẩn. Xét tính đúng sai của các khẳng định sau:'''
                     % (phut, exp_init))

    # Mệnh đề a
    nb_da_1_d = '\\True Sau $%s\\text{ phút}$ đầu tiên, số lượng vi khuẩn là $10^%s \\cdot 2^1$ tế bào' % (phut, exp_init)
    nb_da_1_s = 'Sau $%s\\text{ phút}$ đầu tiên, số lượng vi khuẩn là $10^%s + 2$ tế bào' % (phut, exp_init)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Sau $%s\\text{ phút}$, vi khuẩn nhân đôi $1$ lần nên số tế bào là $10^%s \\cdot 2^1$ tế bào.'''
                    % (phut, exp_init))
    list_nb_2 = [loigiai_nb_1]

    # Mệnh đề b
    th_da_1_d = '\\True Sau $1\\text{ giờ}$ (tức lúc $9\\text{ giờ sáng}$), vi khuẩn đã trải qua $%s$ lần phân chia nên số lượng là $10^%s \\cdot 2^%s$ tế bào' % (lan_1h, exp_init, lan_1h)
    th_da_1_s = 'Sau $1\\text{ giờ}$ (tức lúc $9\\text{ giờ sáng}$), số lượng vi khuẩn là $10^%s \\cdot %s$ tế bào' % (exp_init, lan_1h)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Đổi $1\\text{ giờ} = 60\\text{ phút}$, số lần phân chia là $60 : %s = %s$ lần, nên số tế bào là $10^%s \\cdot 2^%s$.'''
                    % (phut, lan_1h, exp_init, lan_1h))
    list_th_2 = [loigiai_th_1]

    # Mệnh đề c
    vd_da_1_d = '\\True Đến $10\\text{ giờ sáng}$ cùng ngày, số lượng vi khuẩn trong môi trường là $10^%s \\cdot 2^{%s}$ tế bào' % (exp_init, lan_2h)
    vd_da_1_s = 'Đến $10\\text{ giờ sáng}$ cùng ngày, số lượng vi khuẩn trong môi trường là $10^%s \\cdot 2^{%s}$ tế bào' % (exp_init, lan_1h + 1)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Từ $8\\text{ giờ}$ đến $10\\text{ giờ}$ là $2\\text{ giờ} = 120\\text{ phút}$, trải qua $120 : %s = %s$ lần phân chia nên số tế bào là $10^%s \\cdot 2^{%s}$.'''
                    % (phut, lan_2h, exp_init, lan_2h))
    list_vd_2 = [loigiai_vd_1]

    # Mệnh đề d
    vdc_da_1_d = '\\True Số lượng vi khuẩn lúc $10\\text{ giờ sáng}$ gấp $%s$ lần số lượng vi khuẩn lúc $9\\text{ giờ sáng}$' % ti_so
    vdc_da_1_s = 'Số lượng vi khuẩn lúc $10\\text{ giờ sáng}$ gấp $2$ lần số lượng vi khuẩn lúc $9\\text{ giờ sáng}$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Tỉ số lượng vi khuẩn lúc $10\\text{ giờ}$ và $9\\text{ giờ}$ là $\\dfrac{10^%s \\cdot 2^{%s}}{10^%s \\cdot 2^%s} = 2^{%s - %s} = 2^%s = %s$ lần.'''
                     % (exp_init, lan_2h, exp_init, lan_1h, lan_2h, lan_1h, lan_2h - lan_1h, ti_so))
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
