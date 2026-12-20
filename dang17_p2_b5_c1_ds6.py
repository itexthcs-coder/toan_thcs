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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D



def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang17_p2_b5_c1_ds6(self):
    phong = random.choice([24, 28, 32, 36])
    bong_moi_phong = random.choice([6, 8, 10])
    tong_bong = phong * bong_moi_phong
    gia = random.choice([85, 90, 95, 96])
    tong_tien_nghin = tong_bong * gia
    tong_tien = tong_tien_nghin * 1000
    noidungcauhoi = "Một trường học lên kế hoạch thay toàn bộ bóng đèn cho $%s$ phòng học, mỗi phòng cần $%s$ bóng đèn LED. Giá mỗi bóng đèn LED là $%s\\,000$ đồng. Xét tính đúng, sai của các phát biểu sau:" % (phong, bong_moi_phong, gia)

    list_nb_da_1 = [
        "\\True Tổng số bóng đèn LED nhà trường cần mua là $%s$ bóng" % tong_bong,
        "Tổng số bóng đèn LED nhà trường cần mua là $%s$ bóng" % (phong + bong_moi_phong),
    ]
    loigiai_nb_1 = "Tổng số bóng đèn cần mua là: $%s \\cdot %s = %s$ (bóng)." % (phong, bong_moi_phong, tong_bong)

    tien_1_phong = bong_moi_phong * gia * 1000
    list_th_da_1 = [
        "\\True Chi phí mua bóng đèn cho mỗi phòng học là $%s$ đồng" % fmt_int_space(tien_1_phong),
        "Chi phí mua bóng đèn cho mỗi phòng học là $%s$ đồng" % fmt_int_space(tien_1_phong + 100000),
    ]
    loigiai_th_1 = "Chi phí cho mỗi phòng là: $%s \\cdot %s\\,000 = %s$ (đồng)." % (bong_moi_phong, gia, fmt_int_space(tien_1_phong))

    list_vd_da_1 = [
        "\\True Tổng số tiền nhà trường phải trả để mua đủ bóng đèn cho cả $%s$ phòng học là $%s$ đồng" % (phong, fmt_int_space(tong_tien)),
        "Tổng số tiền nhà trường phải trả nhỏ hơn $%s$ đồng" % fmt_int_space(tong_tien - 1000000),
    ]
    loigiai_vd_1 = "Tổng số tiền cần trả là: $%s \\cdot %s\\,000 = %s$ (đồng)." % (tong_bong, gia, fmt_int_space(tong_tien))

    con_du = 250 - tong_bong
    if con_du > 0:
        list_vdc_da_1 = [
            "\\True Nếu cửa hàng chuẩn bị $250$ bóng đèn LED thì sau khi giao đủ cho trường vẫn còn dư $%s$ bóng" % con_du,
            "Cửa hàng có $250$ bóng đèn LED sẽ không đủ giao cho nhà trường",
        ]
        loigiai_vdc_1 = "Vì $250 > %s$ nên cửa hàng giao đủ và còn dư $250 - %s = %s$ bóng." % (tong_bong, tong_bong, con_du)
    else:
        list_vdc_da_1 = [
            "\\True Nếu cửa hàng chỉ có $200$ bóng đèn LED thì sẽ còn thiếu $%s$ bóng nữa mới đủ cho nhà trường" % (tong_bong - 200),
            "Cửa hàng có $200$ bóng đèn LED là đủ lắp cho toàn bộ $%s$ phòng học" % phong,
        ]
        loigiai_vdc_1 = "Vì $%s > 200$ nên cửa hàng còn thiếu $%s - 200 = %s$ bóng." % (tong_bong, tong_bong, tong_bong - 200)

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

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
