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

def bt_dang14_p2_b3_c2_ds7(self):
    # Dạng 14: Ước lượng phần nguyên và khoảng giá trị của số thực vô tỉ
    m = random.choice([4, 5, 6, 7])
    n = random.randint(m*m + 1, m*m + m)
    c_add = random.choice([1, 2])
    k_low = m + c_add
    k_high = k_low + 1
    half_str = "%s,5" % k_low

    noidungcauhoi = ("""Xét số thực $k = \\sqrt{%s} + %s$. Xét tính đúng sai của các khẳng định sau:""" % (n, c_add))

    nb_da_1_d = "\\True Vì $%s < %s < %s$ nên $%s < \\sqrt{%s} < %s$" % (m*m, n, (m+1)**2, m, n, m+1)
    nb_da_1_s = "Vì $%s < %s < %s$ nên $%s < \\sqrt{%s} < %s$" % (m*m, n, (m+1)**2, m*m, n, (m+1)**2)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ("""Theo tính chất căn bậc hai số học, vì $0 < %s < %s < %s$ nên $\\sqrt{%s} < \\sqrt{%s} < \\sqrt{%s}$, tức là $%s < \\sqrt{%s} < %s$.""" % (m*m, n, (m+1)**2, m*m, n, (m+1)**2, m, n, m+1))

    th_da_1_d = "\\True Số $k$ nằm giữa hai số tự nhiên liên tiếp là $%s$ và $%s$" % (k_low, k_high)
    th_da_1_s = "Số $k$ nằm giữa hai số tự nhiên liên tiếp là $%s$ và $%s$" % (m, m+1)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ("""Từ $%s < \\sqrt{%s} < %s$, cộng thêm $%s$ vào các vế ta được $%s < \\sqrt{%s} + %s < %s$, hay $%s < k < %s$.""" % (m, n, m+1, c_add, k_low, n, c_add, k_high, k_low, k_high))

    vd_da_1_d = "\\True Giá trị của $k$ nhỏ hơn $%s$" % (half_str)
    vd_da_1_s = "Giá trị của $k$ lớn hơn $%s$" % (half_str)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    sq_half = Decimal(str(m) + ".5") ** 2
    sq_half_str = str(sq_half).replace(".", ",")
    loigiai_vd_1 = ("""Ta có $(%s,5)^2 = %s$. Vì $%s < %s$ nên $\\sqrt{%s} < %s,5$, suy ra $k = \\sqrt{%s} + %s < %s,5 + %s = %s$.""" % (m, sq_half_str, n, sq_half_str, n, m, n, c_add, m, c_add, half_str))

    vdc_da_1_d = "\\True Có $%s$ số tự nhiên khác $0$ nhỏ hơn $k$" % (k_low)
    vdc_da_1_s = "Có $%s$ số tự nhiên khác $0$ nhỏ hơn $k$" % (k_high)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ("""Vì $%s < k < %s$ nên các số tự nhiên khác $0$ nhỏ hơn $k$ là $1; 2; \\dots; %s$. Vậy có tất cả $%s$ số tự nhiên khác $0$ nhỏ hơn $k$.""" % (k_low, k_high, k_low, k_low))

    def count_true_answers(answers):
        return sum("\\True" in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
    random.shuffle(combined_nb)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)

    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    random.shuffle(combined_th)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)

    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    random.shuffle(combined_vd)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)

    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
    random.shuffle(combined_vdc)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ("\\begin{minipage}{\\textwidth} \n"
               "\\begin{ex}\n" + str(noidungcauhoi) + "\n"
               "\\choiceTFn \n"
               "{" + str(shuffled_answers_nb[0]) + "}\n"
               "{" + str(shuffled_answers_th[0]) + "}\n"
               "{" + str(shuffled_answers_vd[0]) + "}\n"
               "{" + str(shuffled_answers_vdc[0]) + "}\n"
               "\\loigiai{ \n"
               "\\begin{enumEX}[a)]{1} \n"
               "\\item " + str(shuffled_solutions_nb[0]) + "\n"
               "\\item " + str(shuffled_solutions_th[0]) + "\n"
               "\\item " + str(shuffled_solutions_vd[0]) + "\n"
               "\\item " + str(shuffled_solutions_vdc[0]) + "\n"
               "\\end{enumEX}} \n"
               "\\end{ex}\n \\end{minipage}\n\n")
    return content
