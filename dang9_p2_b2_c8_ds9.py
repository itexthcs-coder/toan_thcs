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


def bt_dang9_p2_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        def fmt_frac(num, den):
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        def pick_wrong_frac(num, den):
            cands = []
            for d2 in [2, 3, 4, 6, 8]:
                for k in range(1, d2):
                    if Fraction(k, d2) != Fraction(num, den):
                        cands.append(fmt_frac(k, d2))
            return random.choice(list(dict.fromkeys(cands)))

        L1, L2 = random.choice([('T', 'H'), ('A', 'B'), ('S', 'N')])
        all_two = [L1 + L1, L1 + L2, L2 + L1, L2 + L2]
        k_two = random.choice([3, 4])
        if k_two == 4:
            bag_two = all_two
        else:
            drop_card = random.choice([L1 + L1, L2 + L2])
            bag_two = [c for c in all_two if c != drop_card]
        bag_one = [L1, L2]
        two_first = random.choice([True, False])

        if two_first:
            bag1, bag2 = bag_two, bag_one
            order_desc = 'trong đó thẻ hai chữ cái đặt trước'
        else:
            bag1, bag2 = bag_one, bag_two
            order_desc = 'trong đó thẻ một chữ cái đặt trước'

        omega = [x_c + y_c for x_c in bag1 for y_c in bag2]
        total = len(omega)
        wrong_total = len(bag1) + len(bag2)

        def fmt_cards(lst):
            return ', '.join(['$' + x_l + '$' for x_l in lst[:-1]]) + ' và $' + lst[-1] + '$'

        noidungcauhoi = (
            'Có hai túi đựng các tấm thẻ. Túi I đựng $%s$ tấm thẻ ghi các chữ cái %s. Túi II đựng $%s$ tấm thẻ ghi các chữ cái %s. Từ mỗi túi rút ngẫu nhiên ra một tấm thẻ rồi ghép hai thẻ lại với nhau để được ba chữ cái, %s.'
            % (len(bag1), fmt_cards(bag1), len(bag2), fmt_cards(bag2), order_desc)
        )

        nb_da_1_d = '\\True Không gian mẫu của phép thử có $%s$ kết quả đồng khả năng' % total
        nb_da_1_s = 'Không gian mẫu của phép thử có $%s$ kết quả đồng khả năng' % wrong_total
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Không gian mẫu là $\\Omega = \\{%s\\}$, gồm $%s \\cdot %s = %s$ kết quả đồng khả năng.' % ('; '.join(omega), len(bag1), len(bag2), total)

        # TH: có hai chữ X và một chữ Y
        X_ch, Y_ch = random.choice([(L2, L1), (L1, L2)])
        fav_e = [w for w in omega if w.count(X_ch) == 2 and w.count(Y_ch) == 1]
        pe = fmt_frac(len(fav_e), total)
        pe_w = pick_wrong_frac(len(fav_e), total)
        pe_step = '\\dfrac{%s}{%s}' % (len(fav_e), total) if pe == '\\dfrac{%s}{%s}' % (len(fav_e), total) else '\\dfrac{%s}{%s} = %s' % (len(fav_e), total, pe)
        th_da_1_d = '\\True Xác suất của biến cố $E$: ``Trong ba chữ cái, có hai chữ $%s$ và một chữ $%s$\'\' là $%s$' % (X_ch, Y_ch, pe)
        th_da_1_s = 'Xác suất của biến cố $E$: ``Trong ba chữ cái, có hai chữ $%s$ và một chữ $%s$\'\' là $%s$' % (X_ch, Y_ch, pe_w)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            'Các kết quả thuận lợi cho biến cố $E$ là $%s$, suy ra $n(E) = %s$.\\\\\n'
            'Vậy $P(E) = %s$.'
            % ('; '.join(fav_e), len(fav_e), pe_step)
        )

        # VD: có nhiều nhất hai chữ Z (chọn chữ Z sao cho 0 < n(F) < total)
        z_cands = [ch for ch in [L1, L2] if 0 < len([w for w in omega if w.count(ch) <= 2]) < total]
        Z_ch = random.choice(z_cands) if z_cands else L1
        fav_f = [w for w in omega if w.count(Z_ch) <= 2]
        pf = fmt_frac(len(fav_f), total)
        pf_w = pick_wrong_frac(len(fav_f), total)
        pf_step = '\\dfrac{%s}{%s}' % (len(fav_f), total) if pf == '\\dfrac{%s}{%s}' % (len(fav_f), total) else '\\dfrac{%s}{%s} = %s' % (len(fav_f), total, pf)
        vd_da_1_d = '\\True Xác suất của biến cố $F$: ``Trong ba chữ cái, có nhiều nhất hai chữ $%s$\'\' là $%s$' % (Z_ch, pf)
        vd_da_1_s = 'Xác suất của biến cố $F$: ``Trong ba chữ cái, có nhiều nhất hai chữ $%s$\'\' là $%s$' % (Z_ch, pf_w)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Có $%s$ kết quả thuận lợi cho biến cố $F$ là $%s$.\\\\\n'
            'Vậy $P(F) = %s$.'
            % (len(fav_f), '; '.join(fav_f), pf_step)
        )

        # VDC: ba chữ cái ghép được đều giống nhau (hoặc chữ cái đầu là L1)
        fav_g = [w for w in omega if len(set(w)) == 1]
        pg = fmt_frac(len(fav_g), total)
        pg_w = pick_wrong_frac(len(fav_g), total)
        pg_step = '\\dfrac{%s}{%s}' % (len(fav_g), total) if pg == '\\dfrac{%s}{%s}' % (len(fav_g), total) else '\\dfrac{%s}{%s} = %s' % (len(fav_g), total, pg)
        vdc_da_1_d = '\\True Xác suất của biến cố $G$: ``Ba chữ cái ghép được đều giống nhau\'\' là $%s$' % pg
        vdc_da_1_s = 'Xác suất của biến cố $G$: ``Ba chữ cái ghép được đều giống nhau\'\' là $%s$' % pg_w
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Các kết quả thuận lợi cho biến cố $G$ là $%s$, suy ra $n(G) = %s$.\\\\\n'
            'Vậy $P(G) = %s$.'
            % ('; '.join(fav_g), len(fav_g), pg_step)
        )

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
