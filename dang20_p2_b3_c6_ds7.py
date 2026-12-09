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

# Dạng 20: Ứng dụng thực tế về góp vốn mua máy và chia lợi nhuận theo tỉ lệ thuận
def bt_dang20_p2_b3_c6_ds7(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k_von = random.choice([35, 40, 45])
        tong_von = 12 * k_von
        v1, v2, v3 = 3 * k_von, 4 * k_von, 5 * k_von
        chenh_31 = v3 - v1
        
        k_lai = random.choice([6, 7, 8])
        tong_lai = 12 * k_lai
        l1, l2, l3 = 3 * k_lai, 4 * k_lai, 5 * k_lai

        noidungcauhoi = ('''Ba bác nông dân góp vốn mua chung một chiếc máy gặt đập liên hợp hết $%s\\text{ triệu đồng}$ theo tỉ lệ thuận với diện tích ruộng của mỗi người. Bác An có $1,5\\text{ ha}$, bác Bình có $2\\text{ ha}$ và bác Cường có $2,5\\text{ ha}$. Sau một vụ mùa, số tiền lãi thu được từ việc cho thuê máy là $%s\\text{ triệu đồng}$ cũng được chia tỉ lệ thuận với số vốn đã góp. Xét tính đúng sai của các khẳng định sau:''' % (tong_von, tong_lai))

        nb_da_1_d = '\\True Số vốn góp của bác An, bác Bình, bác Cường lần lượt tỉ lệ thuận với $3; 4; 5$'
        nb_da_1_s = 'Số vốn góp của bác An, bác Bình, bác Cường lần lượt tỉ lệ thuận với $15; 2; 25$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Ta có tỉ lệ diện tích ruộng là $1,5 : 2 : 2,5 = 15 : 20 : 25 = 3 : 4 : 5$. Do đó số vốn góp của ba bác tỉ lệ thuận với $3; 4; 5$.''')

        th_da_1_d = '\\True Bác Cường góp nhiều vốn hơn bác An là $%s\\text{ triệu đồng}$' % (chenh_31)
        th_da_1_s = 'Bác Cường góp nhiều vốn hơn bác An là $%s\\text{ triệu đồng}$' % (v2 - v1)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Gọi số vốn góp của bác An, bác Bình, bác Cường lần lượt là $x, y, z$ (triệu đồng). Ta có $\\dfrac{x}{3} = \\dfrac{y}{4} = \\dfrac{z}{5} = \\dfrac{x + y + z}{3 + 4 + 5} = \\dfrac{%s}{12} = %s$. Suy ra bác Cường góp nhiều hơn bác An là $z - x = (5 - 3) \\cdot %s = %s$ (triệu đồng).''' % (tong_von, k_von, k_von, chenh_31))

        vd_da_1_d = '\\True Số tiền lãi bác Bình nhận được sau vụ mùa là $%s\\text{ triệu đồng}$' % (l2)
        vd_da_1_s = 'Số tiền lãi bác Bình nhận được sau vụ mùa là $%s\\text{ triệu đồng}$' % (l3)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Gọi số tiền lãi ba bác nhận được lần lượt là $a, b, c$ (triệu đồng). Ta có $\\dfrac{a}{3} = \\dfrac{b}{4} = \\dfrac{c}{5} = \\dfrac{a + b + c}{3 + 4 + 5} = \\dfrac{%s}{12} = %s$. Vậy số tiền lãi bác Bình nhận được là $b = 4 \\cdot %s = %s$ (triệu đồng).''' % (tong_lai, k_lai, k_lai, l2))

        vdc_da_1_d = '\\True Tổng số tiền lãi của bác An và bác Cường nhận được gấp đôi số tiền lãi của bác Bình'
        vdc_da_1_s = 'Tổng số tiền lãi của bác An và bác Cường nhận được bằng số tiền lãi của bác Bình'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Tổng số tiền lãi của bác An và bác Cường là $a + c = (3 + 5) \\cdot %s = %s$ (triệu đồng), gấp đôi số tiền lãi của bác Bình ($%s$ triệu đồng).''' % (k_lai, l1 + l3, l2))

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

        list_nb_1, list_th_1, list_vd_1, list_vdc_1 = [nb_da_1], [th_da_1], [vd_da_1], [vdc_da_1]
        list_nb_2, list_th_2, list_vd_2, list_vdc_2 = [loigiai_nb_1], [loigiai_th_1], [loigiai_vd_1], [loigiai_vdc_1]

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
