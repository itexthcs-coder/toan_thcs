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


def bt_dang8_p2_b1_c5_ds7(self):
    # Dạng 8: Dãy số liệu dạng phân số biểu thị tỉ lệ và chuyển đổi sang mức đánh giá
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pool = [
            (Rational(1, 3), "\\dfrac{1}{3}"),
            (Rational(1, 2), "\\dfrac{1}{2}"),
            (Rational(2, 3), "\\dfrac{2}{3}"),
            (Rational(1, 4), "\\dfrac{1}{4}"),
            (Rational(3, 4), "\\dfrac{3}{4}"),
            (Rational(1, 5), "\\dfrac{1}{5}"),
            (Rational(2, 5), "\\dfrac{2}{5}"),
            (Rational(3, 5), "\\dfrac{3}{5}"),
            (Rational(4, 5), "\\dfrac{4}{5}"),
            (Rational(1, 6), "\\dfrac{1}{6}"),
            (Rational(5, 6), "\\dfrac{5}{6}"),
            (Rational(3, 8), "\\dfrac{3}{8}"),
            (Rational(5, 8), "\\dfrac{5}{8}"),
            (Rational(7, 8), "\\dfrac{7}{8}"),
            (Rational(3, 10), "\\dfrac{3}{10}"),
            (Rational(7, 10), "\\dfrac{7}{10}"),
            (Rational(9, 10), "\\dfrac{9}{10}")
        ]
        chosen = random.sample(pool, 4)
        (f1, s1), (f2, s2), (f3, s3), (f4, s4) = chosen
        sorted_pairs = sorted(chosen, key=lambda item: item[0])
        min_s = sorted_pairs[0][1]
        wrong_min_s = sorted_pairs[1][1]
        inc_str = "; ".join(["$%s$" % p[1] for p in sorted_pairs])

        noidungcauhoi = (
            "Cho dãy dữ liệu gồm các phân số biểu thị tỉ lệ hoàn thành công việc của $4$ nhóm học tập: $%s; %s; %s; %s$.\\\\"
            "\\begin{center}"
            "\\begin{tabular}{|c|c|c|c|c|}"
            "\\hline\n"
            "\\textbf{Nhóm} & Nhóm $1$ & Nhóm $2$ & Nhóm $3$ & Nhóm $4$ \\\\"
            "\\hline\n"
            "\\textbf{Tỉ lệ hoàn thành} & $%s$ & $%s$ & $%s$ & $%s$ \\\\"
            "\\hline\n"
            "\\end{tabular}"
            "\\end{center}"
            "Các khẳng định sau đúng hay sai?"
            % (s1, s2, s3, s4, s1, s2, s3, s4)
        )

        nb_da_1_d = "\\True Đây là một dãy số liệu vì các giá trị đều là số đo tỉ lệ hoàn thành công việc"
        nb_da_1_s = "Đây là dữ liệu không là số vì được viết dưới dạng phân số"
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = "Các phân số $%s; %s; %s; %s$ là các số hữu tỉ biểu thị tỉ lệ định lượng nên đây là dãy số liệu." % (s1, s2, s3, s4)

        th_da_1_d = "\\True Giá trị nhỏ nhất trong dãy dữ liệu này là $%s$" % min_s
        th_da_1_s = "Giá trị nhỏ nhất trong dãy dữ liệu này là $%s$" % wrong_min_s
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = "Quy đồng mẫu số và so sánh các phân số, ta thấy $%s$ là giá trị nhỏ nhất trong bốn phân số đã cho." % min_s

        vd_da_1_d = "\\True Có thể sắp xếp dãy dữ liệu này theo thứ tự tăng dần là: %s" % inc_str
        vd_da_1_s = "Không thể sắp xếp dãy dữ liệu này theo thứ tự tăng dần vì các phân số khác mẫu số"
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = "So sánh từng phân số ta được thứ tự tăng dần chính xác là: %s." % inc_str

        vdc_da_1_d = '\\True Nếu chuyển các tỉ lệ này sang mức đánh giá: dưới $50\\%$ là "Chậm", từ $50\\%$ đến $75\\%$ là "Đạt", trên $75\\%$ là "Vượt mức" thì dữ liệu mới thu được thuộc loại không là số và có sắp thứ tự'
        vdc_da_1_s = 'Nếu chuyển các tỉ lệ này sang mức đánh giá: dưới $50\\%$ là "Chậm", từ $50\\%$ đến $75\\%$ là "Đạt", trên $75\\%$ là "Vượt mức" thì dữ liệu mới thu được không có tính thứ tự'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Các nhãn "Chậm", "Đạt", "Vượt mức" là dữ liệu bằng chữ (không là số) nhưng phân chia rõ mức độ hoàn thành từ thấp đến cao nên có sắp thứ tự.'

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
