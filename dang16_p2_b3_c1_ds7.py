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


def bt_dang16_p2_b3_c1_ds7(self):
    # Dạng 16: Ứng dụng Công nghệ thông tin & Lưu trữ dữ liệu
    k = random.choice([3, 4, 5, 6])
    gb_val = 2 ** k
    exp_mb = k + 10
    exp_byte = k + 30

    noidungcauhoi = ('''Trong tin học, dung lượng bộ nhớ máy tính được tính theo bội số của luỹ thừa cơ số $2$: $1\\text{ KB} = 2^{10}\\text{ Byte}$, $1\\text{ MB} = 2^{10}\\text{ KB}$, $1\\text{ GB} = 2^{10}\\text{ MB}$. Một thẻ nhớ có dung lượng $%s\\text{ GB}$. Xét tính đúng sai của các khẳng định sau:'''
                     % gb_val)

    # Mệnh đề a
    nb_da_1_d = '\\True $%s\\text{ GB}$ viết dưới dạng luỹ thừa cơ số $2$ (đơn vị GB) là $2^{%s}\\text{ GB}$' % (gb_val, k)
    nb_da_1_s = '$%s\\text{ GB}$ viết dưới dạng luỹ thừa cơ số $2$ (đơn vị GB) là $2^{%s}\\text{ GB}$' % (gb_val, k + 1)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Ta có $%s = 2^{%s}$ nên $%s\\text{ GB} = 2^{%s}\\text{ GB}$.'''
                    % (gb_val, k, gb_val, k))
    list_nb_2 = [loigiai_nb_1]

    # Mệnh đề b
    th_da_1_d = '\\True Đổi ra đơn vị MB, thẻ nhớ có dung lượng là $2^{%s}\\text{ MB}$' % exp_mb
    th_da_1_s = 'Đổi ra đơn vị MB, thẻ nhớ có dung lượng là $2^{%s}\\text{ MB}$' % (k * 10)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Vì $1\\text{ GB} = 2^{10}\\text{ MB}$ nên $2^{%s}\\text{ GB} = 2^{%s} \\cdot 2^{10} = 2^{%s + 10} = 2^{%s}\\text{ MB}$.'''
                    % (k, k, k, exp_mb))
    list_th_2 = [loigiai_th_1]

    # Mệnh đề c
    vd_da_1_d = '\\True Đổi ra đơn vị Byte, thẻ nhớ có dung lượng là $2^{%s}\\text{ Byte}$' % exp_byte
    vd_da_1_s = 'Đổi ra đơn vị Byte, thẻ nhớ có dung lượng là $2^{%s}\\text{ Byte}$' % (k + 20)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Ta có $1\\text{ GB} = 2^{10} \\cdot 2^{10} \\cdot 2^{10} = 2^{30}\\text{ Byte}$. Do đó $2^{%s}\\text{ GB} = 2^{%s} \\cdot 2^{30} = 2^{%s}\\text{ Byte}$.'''
                    % (k, k, exp_byte))
    list_vd_2 = [loigiai_vd_1]

    # Mệnh đề d
    vdc_da_1_d = '\\True Thẻ nhớ này chứa được tối đa $2^{%s}$ bức ảnh, biết mỗi bức ảnh có dung lượng $1\\text{ MB}$' % exp_mb
    vdc_da_1_s = 'Thẻ nhớ này chứa được tối đa $2^{%s}$ bức ảnh, biết mỗi bức ảnh có dung lượng $1\\text{ MB}$' % k
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Dung lượng thẻ nhớ là $2^{%s}\\text{ MB}$ nên số bức ảnh $1\\text{ MB}$ chứa được tối đa là $2^{%s} : 1 = 2^{%s}$ bức ảnh.'''
                     % (exp_mb, exp_mb, exp_mb))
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
