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

def bt_dang20_p2_b2_c6_ds7(self):
    # Dạng 20: Thực tế - Quản lý tiến độ dự án & Năng suất lao động
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_du_an = [
            (1200, 12, 4, 15, 300, 5, 900, 8, 40, 23, 8),
            (1800, 15, 5, 20, 400, 4, 1400, 10, 40, 35, 15),
            (1000, 10, 4, 10, 200, 5, 800, 6, 30, 27, 17)
        ]
        tong_ao, tong_ngay, ngay_dau, cn_dau, ao_dau, ns_1ngay, ao_con, ngay_con, ns_con, cn_can, cn_them = random.choice(bo_du_an)

        bang_minh_hoa = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Giai đoạn} & Số ngày & Số công nhân & Số áo hoàn thành \\\\\n'
            '\\hline\n'
            'Giai đoạn 1 & $%s$ & $%s$ & $%s$ \\\\\n'
            '\\hline\n'
            'Giai đoạn 2 & $%s$ & ? & $%s$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (ngay_dau, cn_dau, ao_dau, ngay_con, ao_con)

        noidungcauhoi = ('''Một xưởng may nhận đơn hàng may $%s$ chiếc áo đồng phục dự kiến hoàn thành trong $%s$ ngày. Trong $%s$ ngày đầu tiên, xưởng bố trí $%s$ công nhân làm việc và đã may được $%s$ chiếc áo. Để giao hàng đúng thời hạn $%s$ ngày như hợp đồng (biết năng suất làm việc của mỗi công nhân là như nhau), quản đốc phân xưởng cần tính toán lại nhân sự cho những ngày còn lại.\n%s''' % (tong_ao, tong_ngay, ngay_dau, cn_dau, ao_dau, tong_ngay, bang_minh_hoa))

        nb_da_1_d = '\\True Trung bình mỗi ngày trong $%s$ ngày đầu, một công nhân may được $%s$ chiếc áo' % (ngay_dau, ns_1ngay)
        nb_da_1_s = 'Trung bình mỗi ngày trong $%s$ ngày đầu, một công nhân may được $%s$ chiếc áo' % (ngay_dau, ns_1ngay + 2)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Năng suất của một công nhân trong một ngày là $\\frac{%s}{%s \\cdot %s} = %s$ (chiếc áo/ngày).''' % (ao_dau, cn_dau, ngay_dau, ns_1ngay))

        th_da_1_d = '\\True Số áo còn lại xưởng phải may trong $%s$ ngày cuối là $%s$ chiếc áo' % (ngay_con, ao_con)
        th_da_1_s = 'Số áo còn lại xưởng phải may trong $%s$ ngày cuối là $%s$ chiếc áo' % (ngay_con, ao_con + 100)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Số ngày còn lại là $%s - %s = %s$ (ngày) và số áo còn phải may là $%s - %s = %s$ (chiếc áo).''' % (tong_ngay, ngay_dau, ngay_con, tong_ao, ao_dau, ao_con))

        vd_da_1_d = '\\True Với năng suất như cũ, trong $%s$ ngày cuối, mỗi công nhân sẽ may được $%s$ chiếc áo' % (ngay_con, ns_con)
        vd_da_1_s = 'Với năng suất như cũ, trong $%s$ ngày cuối, mỗi công nhân sẽ may được $%s$ chiếc áo' % (ngay_con, ns_con + 10)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Trong $%s$ ngày cuối, mỗi công nhân may được $%s \\cdot %s = %s$ (chiếc áo).''' % (ngay_con, ns_1ngay, ngay_con, ns_con))

        vdc_da_1_d = '\\True Quản đốc cần bổ sung thêm ít nhất $%s$ công nhân nữa thì mới hoàn thành đơn hàng đúng hạn' % cn_them
        vdc_da_1_s = 'Quản đốc cần bổ sung thêm ít nhất $%s$ công nhân nữa thì mới hoàn thành đơn hàng đúng hạn' % (cn_them - 2)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Số công nhân cần thiết trong giai đoạn 2 là $\\frac{%s}{%s} = %s$ (người), do đó cần ít nhất $%s$ công nhân. Vậy số công nhân cần bổ sung thêm ít nhất là $%s - %s = %s$ (người).''' % (ao_con, ns_con, str(round(ao_con / ns_con, 2)).replace('.', ','), cn_can, cn_can, cn_dau, cn_them))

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
