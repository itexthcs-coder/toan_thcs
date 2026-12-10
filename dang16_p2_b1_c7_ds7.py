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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang16_p2_b1_c7_ds7(self):
    # Dạng 16: Bài toán thực tế tính cước viễn thông di động
    phi_cd = random.choice([40, 50, 60])
    gia_noi = 0.8
    gia_ngoai = 1.2
    x0 = random.choice([30, 45, 50])
    y0 = random.choice([15, 20, 25])
    tong_tien = phi_cd + gia_noi * x0 + gia_ngoai * y0
    str_tong = str(tong_tien).replace('.', ',').replace(',0', '')

    bang_gia = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        '\\textbf{Khoản mục cước} & \\textbf{Đơn giá} \\\\ \\hline\n'
        'Phí thuê bao cố định/tháng & $%s$ nghìn đồng \\\\ \\hline\n'
        'Cước gọi nội mạng ($x$ phút) & $0,8$ nghìn đồng/phút \\\\ \\hline\n'
        'Cước gọi ngoại mạng ($y$ phút) & $1,2$ nghìn đồng/phút \\\\ \\hline\n'
        '\\end{tabular}\n'
        '\\end{center}' % phi_cd
    )

    noidungcauhoi = ('Một gói cước điện thoại di động có bảng giá dịch vụ hàng tháng như sau:\\*' + bang_gia + '\\*Trong tháng, khách hàng gọi $x$ phút nội mạng và $y$ phút ngoại mạng.')

    nb_da_1_d = '\\True Số tiền phải trả cho các cuộc gọi nội mạng trong tháng là $0,8x$ (nghìn đồng)'
    nb_da_1_s = 'Số tiền phải trả cho các cuộc gọi nội mạng trong tháng là $1,2x$ (nghìn đồng)'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Mỗi phút gọi nội mạng có giá $0,8$ nghìn đồng nên gọi $x$ phút nội mạng hết $0,8x$ (nghìn đồng).')
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Biểu thức biểu thị tổng số tiền cước phải trả trong một tháng là $%s + 0,8x + 1,2y$ (nghìn đồng)' % phi_cd
    th_da_1_s = 'Biểu thức biểu thị tổng số tiền cước phải trả trong một tháng là $0,8x + 1,2y$ (nghìn đồng)'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Tổng số tiền cước gồm phí cố định $%s$ nghìn đồng, tiền gọi nội mạng $0,8x$ nghìn đồng và tiền gọi ngoại mạng $1,2y$ nghìn đồng, tức là $%s + 0,8x + 1,2y$ (nghìn đồng).' % (phi_cd, phi_cd))
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Nếu trong tháng đó khách hàng không gọi phút nào ($x = 0, y = 0$) thì số tiền phải trả là $%s$ nghìn đồng' % phi_cd
    vd_da_1_s = 'Nếu trong tháng đó khách hàng không gọi phút nào ($x = 0, y = 0$) thì số tiền phải trả là $0$ đồng'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Thay $x = 0$ và $y = 0$ vào biểu thức cước, ta được: $%s + 0,8 \\cdot 0 + 1,2 \\cdot 0 = %s$ (nghìn đồng).' % (phi_cd, phi_cd))
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Nếu tháng đó bác Nam gọi $%s$ phút nội mạng và $%s$ phút ngoại mạng thì tổng cước phải trả là $%s$ nghìn đồng' % (x0, y0, str_tong)
    vdc_da_1_s = 'Nếu tháng đó bác Nam gọi $%s$ phút nội mạng và $%s$ phút ngoại mạng thì tổng cước phải trả là $%s$ nghìn đồng' % (x0, y0, str(tong_tien - phi_cd).replace('.', ',').replace(',0', ''))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Thay $x = %s$ và $y = %s$ vào biểu thức, ta được: $%s + 0,8 \\cdot %s + 1,2 \\cdot %s = %s + %s + %s = %s$ (nghìn đồng).' % (x0, y0, phi_cd, x0, y0, phi_cd, str(0.8*x0).replace('.', ',').replace(',0', ''), str(1.2*y0).replace('.', ',').replace(',0', ''), str_tong))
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

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
