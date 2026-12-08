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


def bt_dang9_p2_b1_c5_ds7(self):
    # Dạng 9: Tính toán kích thước mẫu phân tầng đảm bảo tính đại diện
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([1, 2])
        nx, ny, nz = 300 * k, 200 * k, 100 * k
        total_u = nx + ny + nz
        sx, sy, sz = 30 * k, 20 * k, 10 * k
        total_s = sx + sy + sz
        equal_s = total_s // 3

        noidungcauhoi = (
            "Một tổng thể nghiên cứu gồm $%s$ đối tượng chia làm $3$ phân nhóm $X, Y, Z$ có số lượng lần lượt là $%s; %s; %s$. "
            "Người ta muốn lấy một mẫu gồm $%s$ đối tượng sao cho tỉ lệ các phân nhóm trong mẫu giống hệt tỉ lệ trong tổng thể.\\\\"
            "\\begin{center}"
            "\\begin{tabular}{|c|c|c|c|c|}"
            "\\hline\n"
            "\\textbf{Phân nhóm} & Nhóm $X$ & Nhóm $Y$ & Nhóm $Z$ & \\textbf{Tổng cộng} \\\\"
            "\\hline\n"
            "\\textbf{Số lượng tổng thể} & $%s$ & $%s$ & $%s$ & $%s$ \\\\"
            "\\hline\n"
            "\\end{tabular}"
            "\\end{center}"
            "Xét tính đúng sai của các khẳng định sau:"
            % (total_u, nx, ny, nz, total_s, nx, ny, nz, total_u)
        )

        nb_da_1_d = "\\True Số lượng đối tượng cần lấy ngẫu nhiên ở nhóm $X$ là $%s$" % sx
        nb_da_1_s = "Số lượng đối tượng cần lấy ngẫu nhiên ở nhóm $X$ là $%s$" % sy
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = "Tỉ lệ mẫu so với tổng thể là $\\dfrac{%s}{%s} = \\dfrac{1}{10}$. Do đó số đối tượng cần lấy ở nhóm $X$ là $\\dfrac{1}{10} \\cdot %s = %s$." % (total_s, total_u, nx, sx)

        th_da_1_d = "\\True Số lượng đối tượng cần lấy ở nhóm $Y$ nhiều hơn nhóm $Z$ là $%s$ đối tượng" % (sy - sz)
        th_da_1_s = "Số lượng đối tượng cần lấy ở nhóm $Y$ nhiều hơn nhóm $Z$ là $%s$ đối tượng" % (sy - sz + 5)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = "Số đối tượng lấy ở nhóm $Y$ là $\\dfrac{1}{10} \\cdot %s = %s$, ở nhóm $Z$ là $\\dfrac{1}{10} \\cdot %s = %s$. Vậy nhóm $Y$ nhiều hơn nhóm $Z$ là $%s - %s = %s$ đối tượng." % (ny, sy, nz, sz, sy, sz, sy - sz)

        vd_da_1_d = "\\True Nếu lấy mỗi nhóm đúng $%s$ đối tượng thì mẫu thu được không phản ánh đúng tỉ trọng của từng nhóm trong tổng thể" % equal_s
        vd_da_1_s = "Nếu lấy mỗi nhóm đúng $%s$ đối tượng thì mẫu thu được vẫn phản ánh đúng tỉ trọng của từng nhóm trong tổng thể" % equal_s
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = "Trong tổng thể, tỉ lệ giữa ba nhóm là $%s : %s : %s = 3 : 2 : 1$. Nếu lấy đều mỗi nhóm $%s$ đối tượng thì tỉ lệ trong mẫu là $1 : 1 : 1$, làm sai lệch tỉ trọng thực tế." % (nx, ny, nz, equal_s)

        vdc_da_1_d = "\\True Cách chọn lấy ngẫu nhiên $%s$ đối tượng ở $X$, $%s$ đối tượng ở $Y$ và $%s$ đối tượng ở $Z$ giúp đảm bảo tính đại diện cao cho mẫu" % (sx, sy, sz)
        vdc_da_1_s = "Chỉ cần chọn ngẫu nhiên $%s$ đối tượng ở riêng nhóm $X$ là đã đảm bảo tính đại diện cho toàn bộ $%s$ đối tượng" % (total_s, total_u)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = "Việc lấy ngẫu nhiên ở cả ba phân nhóm đúng theo tỉ lệ $3 : 2 : 1$ ($%s; %s; %s$) vừa đảm bảo tính ngẫu nhiên vừa giữ đúng cơ cấu của tổng thể." % (sx, sy, sz)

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

        list_nb_1, list_nb_2 = [nb_da_1], [loigiai_nb_1]
        list_th_1, list_th_2 = [th_da_1], [loigiai_th_1]
        list_vd_1, list_vd_2 = [vd_da_1], [loigiai_vd_1]
        list_vdc_1, list_vdc_2 = [vdc_da_1], [loigiai_vdc_1]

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

        content = (
            '\\begin{minipage}{\\textwidth} \n' +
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
            '\\end{ex}\n \\end{minipage}\n\n'
        )
        return content
