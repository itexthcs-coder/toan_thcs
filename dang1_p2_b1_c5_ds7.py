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


def bt_dang1_p2_b1_c5_ds7(self):
    # Dạng 1: Phân biệt số định danh và số liệu (Mã số thí sinh)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nums = sorted(random.sample(range(10, 499), 5))
        codes = ["%03d" % n for n in nums]
        codes_str = "; ".join(codes)
        prefixes = ["A", "B", "C", "D", "E"]
        alpha_codes = ["%s%s" % (prefixes[i], codes[i][:2]) for i in range(5)]
        alpha_str = "; ".join(alpha_codes)

        noidungcauhoi = (
            "Cho dãy dữ liệu ghi lại mã số định danh của các thí sinh tham dự kỳ thi học sinh giỏi cấp tỉnh gồm: $%s$.\\\\"
            "\\begin{center}"
            "\\begin{tabular}{|c|c|c|c|c|c|}"
            "\\hline\n"
            "\\textbf{Thí sinh} & Thí sinh $1$ & Thí sinh $2$ & Thí sinh $3$ & Thí sinh $4$ & Thí sinh $5$ \\\\"
            "\\hline\n"
            "\\textbf{Mã định danh} & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\"
            "\\hline\n"
            "\\end{tabular}"
            "\\end{center}"
            "Xét tính đúng sai của các khẳng định sau về dãy dữ liệu này:"
            % (codes_str, codes[0], codes[1], codes[2], codes[3], codes[4])
        )

        nb_da_1_d = "\\True Các giá trị trong dãy dữ liệu này không dùng để thực hiện các phép tính toán học như tính trung bình cộng"
        nb_da_1_s = "Các giá trị trong dãy dữ liệu này dùng để thực hiện các phép tính cộng, trừ và tính trung bình cộng"
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = "Mã số định danh của thí sinh là ký hiệu để phân biệt từng thí sinh, không biểu thị độ lớn đo lường nên không dùng để tính toán như tính trung bình cộng."

        th_da_1_d = "\\True Dãy dữ liệu trên được viết dưới dạng các chữ số nhưng không phải là dãy số liệu (dữ liệu định lượng)"
        th_da_1_s = "Dãy dữ liệu trên được viết dưới dạng các chữ số nên đây là dãy số liệu (dữ liệu định lượng)"
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = "Mặc dù các mã số $%s$ được viết bằng chữ số, chúng chỉ đóng vai trò như tên gọi định danh nên đây là dữ liệu không là số (dữ liệu định tính)." % codes_str

        vd_da_1_d = "\\True Đây là dữ liệu không là số và không thể sắp xếp theo thứ tự hơn kém về mặt bản chất"
        vd_da_1_s = "Đây là dữ liệu không là số nhưng có thể sắp xếp theo thứ tự tăng dần về năng lực của thí sinh"
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = "Các mã số định danh ngang hàng nhau về mặt phân loại, không phản ánh thứ bậc cao thấp nên thuộc loại dữ liệu không là số và không thể sắp thứ tự."

        vdc_da_1_d = "\\True Nếu thay đổi cách ghi mã số thành $%s$ thì bản chất phân loại của dãy dữ liệu này vẫn không thay đổi" % alpha_str
        vdc_da_1_s = "Nếu thay đổi cách ghi mã số thành $%s$ thì bản chất phân loại của dãy dữ liệu này thay đổi từ định lượng sang định tính" % alpha_str
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = "Cả hai cách ghi $%s$ và $%s$ đều là mã định danh nên đều thuộc cùng một loại là dữ liệu không là số, không sắp thứ tự; do đó bản chất phân loại không thay đổi." % (codes_str, alpha_str)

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
