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

def bt_dang19_p2_b3_c2_ds7(self):
    # Dạng 19: Ứng dụng thực tế - Chế biến thực phẩm, chia tỉ lệ và đối chiếu cân đo
    cases = [
        (5, 6, "0,8(3)", 4, 10, 3, "3,(3)", Decimal("3.33"), Decimal("3.34")),
        (7, 6, "1,1(6)", 5, 35, 6, "5,8(3)", Decimal("5.83"), Decimal("5.84")),
        (8, 6, "1,(3)", 4, 16, 3, "5,(3)", Decimal("5.33"), Decimal("5.34"))
    ]
    total_kg, parts, one_per_str, take_parts, num_f, den_f, take_per_str, scale_ok, scale_wrong = random.choice(cases)

    def fmt(val):
        return str(val).replace(".", ",")

    noidungcauhoi = ("""Một đầu bếp chia đều $%s\\text{ kg}$ bột mì làm bánh thành $%s$ phần bằng nhau để làm $%s$ ổ bánh mì cỡ lớn. Sau đó đầu bếp lấy $%s$ phần bột đem cân thử trên cân điện tử có độ chia nhỏ nhất là $0,01\\text{ kg}$ (làm tròn đến chữ số thập phân thứ hai). Xét tính đúng sai của các khẳng định sau:""" % (total_kg, parts, parts, take_parts))

    nb_da_1_d = "\\True Khối lượng lí thuyết của mỗi phần bột là $\\dfrac{%s}{%s}\\text{ kg}$, viết dưới dạng số thập phân vô hạn tuần hoàn là $%s\\text{ kg}$" % (total_kg, parts, one_per_str)
    nb_da_1_s = "Khối lượng lí thuyết của mỗi phần bột là một số thập phân hữu hạn"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ("""Chia đều $%s\\text{ kg}$ thành $%s$ phần bằng nhau thì mỗi phần nặng $\\dfrac{%s}{%s} = %s\\text{ kg}$.""" % (total_kg, parts, total_kg, parts, one_per_str))

    th_da_1_d = "\\True Tổng khối lượng lí thuyết của $%s$ phần bột là $%s\\text{ kg}$" % (take_parts, take_per_str)
    th_da_1_s = "Tổng khối lượng lí thuyết của $%s$ phần bột là $%s\\text{ kg}$" % (take_parts, fmt(scale_ok))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ("""Tổng khối lượng lí thuyết của $%s$ phần bột là $%s \\cdot \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\text{ kg}$.""" % (take_parts, take_parts, total_kg, parts, num_f, den_f, take_per_str))

    vd_da_1_s = "\\True Con số hiển thị trên màn hình cân điện tử khi cân $%s$ phần bột là $%s\\text{ kg}$" % (take_parts, fmt(scale_wrong))
    vd_da_1_d = "Con số hiển thị trên màn hình cân điện tử khi cân $%s$ phần bột là $%s\\text{ kg}$" % (take_parts, fmt(scale_ok))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ("""Làm tròn số $%s$ đến chữ số thập phân thứ hai (vì chữ số hàng phần nghìn là $3 < 5$) ta được kết quả hiển thị trên cân là $%s\\text{ kg}$.""" % (take_per_str, fmt(scale_ok)))

    vdc_da_1_d = "\\True Chênh lệch giữa khối lượng thực tế hiển thị trên cân và khối lượng lí thuyết của $%s$ phần bột nhỏ hơn $0,004\\text{ kg}$" % (take_parts)
    vdc_da_1_s = "Chênh lệch giữa khối lượng thực tế hiển thị trên cân và khối lượng lí thuyết của $%s$ phần bột lớn hơn $0,005\\text{ kg}$" % (take_parts)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ("""Độ chênh lệch là $|%s - %s| = 0,00(3)\\text{ kg}$. Vì $0,00333... < 0,004$ nên độ chênh lệch nhỏ hơn $0,004\\text{ kg}$.""" % (fmt(scale_ok), take_per_str))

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
