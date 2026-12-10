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

def bt_dang20_p2_b1_c7_ds7(self):
    # Dạng 20: Bài toán thực tế tính tiền điện sinh hoạt bậc thang
    gia1 = 1.8
    gia2 = 1.9
    tien_b1 = 50 * gia1 # 90
    x0 = random.choice([75, 80, 85, 90])
    tien_x0 = 1.9 * x0 - 5
    str_tien_x0 = str(round(tien_x0, 1)).replace('.', ',').replace(',0', '')
    str_sai_x0 = str(round(1.9 * x0, 1)).replace('.', ',').replace(',0', '')

    bang_dien = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        '\\textbf{Bậc thang tiêu thụ điện} & \\textbf{Giá bán lẻ (nghìn đồng/$\\text{kWh}$)} \\\\ \\hline\n'
        'Bậc 1: Từ $0$ đến $50\\text{ kWh}$ & $1,8$ \\\\ \\hline\n'
        'Bậc 2: Từ $51$ đến $100\\text{ kWh}$ & $1,9$ \\\\ \\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Giá bán lẻ điện sinh hoạt hai bậc đầu tiên của một hộ gia đình được cho trong bảng sau:\\*' + bang_dien + '\\*Trong tháng, hộ gia đình ông Bình tiêu thụ hết $x\\text{ kWh}$ điện (với $50 < x \\le 100$).')

    nb_da_1_d = '\\True Số điện tiêu thụ ở Bậc 2 của nhà ông Bình là $x - 50\\text{ (kWh)}$'
    nb_da_1_s = 'Số điện tiêu thụ ở Bậc 2 của nhà ông Bình là $50 - x\\text{ (kWh)}$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Vì $50 < x \\le 100$ nên $50\\text{ kWh}$ đầu tính ở Bậc 1, phần còn lại tính ở Bậc 2 là $x - 50\\text{ (kWh)}$.')
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Số tiền điện nhà ông Bình phải trả cho $50\\text{ kWh}$ đầu tiên là $90$ nghìn đồng'
    th_da_1_s = 'Số tiền điện nhà ông Bình phải trả cho $50\\text{ kWh}$ đầu tiên là $95$ nghìn đồng'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Số tiền điện cho $50\\text{ kWh}$ ở Bậc 1 là $50 \\cdot 1,8 = 90$ (nghìn đồng).')
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Biểu thức biểu thị tổng số tiền điện nhà ông Bình phải trả trong tháng là $1,9x - 5$ (nghìn đồng)'
    vd_da_1_s = 'Biểu thức biểu thị tổng số tiền điện nhà ông Bình phải trả trong tháng là $1,9x + 90$ (nghìn đồng)'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Tổng số tiền điện phải trả là: $90 + 1,9(x - 50) = 90 + 1,9x - 95 = 1,9x - 5$ (nghìn đồng).')
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Nếu tháng đó nhà ông Bình dùng hết $%s\\text{ kWh}$ điện thì số tiền phải trả là $%s$ nghìn đồng' % (x0, str_tien_x0)
    vdc_da_1_s = 'Nếu tháng đó nhà ông Bình dùng hết $%s\\text{ kWh}$ điện thì số tiền phải trả là $%s$ nghìn đồng' % (x0, str_sai_x0)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Thay $x = %s$ vào biểu thức $1,9x - 5$, ta được: $1,9 \\cdot %s - 5 = %s - 5 = %s$ (nghìn đồng).' % (x0, x0, str_sai_x0, str_tien_x0))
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
