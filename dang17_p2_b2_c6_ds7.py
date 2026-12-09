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

def bt_dang17_p2_b2_c6_ds7(self):
    # Dạng 17: Thực tế - Chia chi phí thuê máy nông nghiệp theo diện tích ruộng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        s1 = random.choice([3, 4, 5])
        s2 = s1 + 2
        s3 = 2 * s1
        tong_sao = s1 + s2 + s3
        don_gia_nghin = random.choice([600, 700, 800])
        don_gia_tr = str(don_gia_nghin / 1000).replace('.', ',')
        tong_tien_tr_num = round(tong_sao * (don_gia_nghin / 1000), 2)
        tong_tien_tr = str(tong_tien_tr_num).replace('.', ',')
        tien2_tr = str(round(s2 * (don_gia_nghin / 1000), 2)).replace('.', ',')
        tien2_sai_tr = str(round((s2 + 0.5) * (don_gia_nghin / 1000), 2)).replace('.', ',')

        bang_minh_hoa = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Hộ nông dân} & Hộ thứ nhất & Hộ thứ hai & Hộ thứ ba \\\\\n'
            '\\hline\n'
            '\\textbf{Diện tích ruộng (sào)} & $%s$ & $%s$ & $%s$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (s1, s2, s3)

        noidungcauhoi = ('''Ba hộ nông dân cùng thuê chung một máy gặt đập liên hợp để thu hoạch lúa với tổng chi phí thuê máy là $%s$ triệu đồng. Số tiền mỗi hộ phải trả tỉ lệ thuận với diện tích ruộng được gặt của hộ đó (theo bảng dưới đây).\n%s''' % (tong_tien_tr, bang_minh_hoa))

        nb_da_1_d = '\\True Gọi số tiền phải trả của ba hộ lần lượt là $a, b, c$ (triệu đồng), ta có $\\frac{a}{%s} = \\frac{b}{%s} = \\frac{c}{%s}$' % (s1, s2, s3)
        nb_da_1_s = 'Gọi số tiền phải trả của ba hộ lần lượt là $a, b, c$ (triệu đồng), ta có $\\frac{a}{%s} = \\frac{b}{%s} = \\frac{c}{%s}$' % (s3, s2, s1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Vì số tiền phải trả tỉ lệ thuận với diện tích ruộng nên $\\frac{a}{%s} = \\frac{b}{%s} = \\frac{c}{%s}$.''' % (s1, s2, s3))

        th_da_1_d = '\\True Chi phí thuê máy tính trên mỗi sào ruộng là $%s$ triệu đồng ($%s\\,000$ đồng)' % (don_gia_tr, don_gia_nghin)
        th_da_1_s = 'Chi phí thuê máy tính trên mỗi sào ruộng là $%s$ triệu đồng' % str(round(don_gia_nghin / 1000 + 0.1, 2)).replace('.', ',')
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Áp dụng tính chất dãy tỉ số bằng nhau: $\\frac{a}{%s} = \\frac{b}{%s} = \\frac{c}{%s} = \\frac{a + b + c}{%s} = \\frac{%s}{%s} = %s$ (triệu đồng/sào).''' % (s1, s2, s3, tong_sao, tong_tien_tr, tong_sao, don_gia_tr))

        vd_da_1_d = '\\True Hộ thứ ba phải trả số tiền nhiều gấp đôi hộ thứ nhất'
        vd_da_1_s = 'Hộ thứ ba phải trả số tiền nhiều gấp ba lần hộ thứ nhất'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Vì diện tích ruộng hộ thứ ba ($%s$ sào) gấp đôi diện tích ruộng hộ thứ nhất ($%s$ sào) nên số tiền hộ thứ ba phải trả gấp đôi hộ thứ nhất.''' % (s3, s1))

        vdc_da_1_d = '\\True Hộ thứ hai phải trả số tiền là $%s$ triệu đồng' % tien2_tr
        vdc_da_1_s = 'Hộ thứ hai phải trả số tiền là $%s$ triệu đồng' % tien2_sai_tr
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Số tiền hộ thứ hai phải trả là $b = %s \\cdot %s = %s$ (triệu đồng).''' % (s2, don_gia_tr, tien2_tr))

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
        combined_nb = list(zip(list_nb_1, list_nb_2))
        random.shuffle(combined_nb)
        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)

        list_th_1, list_th_2 = [th_da_1], [loigiai_th_1]
        combined_th = list(zip(list_th_1, list_th_2))
        random.shuffle(combined_th)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)

        list_vd_1, list_vd_2 = [vd_da_1], [loigiai_vd_1]
        combined_vd = list(zip(list_vd_1, list_vd_2))
        random.shuffle(combined_vd)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)

        list_vdc_1, list_vdc_2 = [vdc_da_1], [loigiai_vdc_1]
        combined_vdc = list(zip(list_vdc_1, list_vdc_2))
        random.shuffle(combined_vdc)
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
