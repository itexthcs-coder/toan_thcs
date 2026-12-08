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


def bt_dang16_p2_b1_c5_ds7(self):
    # Dạng 16 (Thực tế): Khảo sát mức độ hài lòng dịch vụ bảo hành siêu thị điện máy
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n_vip = random.choice([80, 100, 120])
        price_min = random.choice([25, 30, 35])

        noidungcauhoi = (
            "Một chuỗi siêu thị điện máy muốn khảo sát mức độ hài lòng của khách hàng đối với dịch vụ bảo hành sản phẩm trong năm qua. "
            "Bộ phận chăm sóc khách hàng đề xuất hai phương án:\\\\"
            "\\begin{center}"
            "\\begin{tabular}{|c|p{10.5cm}|}"
            "\\hline\n"
            "\\textbf{Phương án} & \\textbf{Đối tượng lấy ý kiến khảo sát} \\\\"
            "\\hline\n"
            "Phương án $1$ & Gửi phiếu khảo sát tới ngẫu nhiên khách hàng ở tất cả các nhóm sản phẩm đã từng đến trung tâm bảo hành trong năm \\\\"
            "\\hline\n"
            "Phương án $2$ & Chỉ gọi điện phỏng vấn $%s$ khách hàng vừa mua tivi màn hình lớn có giá trị trên $%s$ triệu đồng trong tháng gần nhất \\\\"
            "\\hline\n"
            "\\end{tabular}"
            "\\end{center}"
            "Xét tính đúng sai của các nhận định sau:"
            % (n_vip, price_min)
        )

        nb_da_1_d = "\\True Đối tượng mục tiêu của cuộc khảo sát này là tất cả các khách hàng đã sử dụng dịch vụ bảo hành của siêu thị"
        nb_da_1_s = "Đối tượng mục tiêu của cuộc khảo sát này chỉ là những khách hàng mua tivi có giá trên $%s$ triệu đồng" % price_min
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = "Mục đích của siêu thị là đánh giá chất lượng dịch vụ bảo hành chung nên đối tượng quan tâm là toàn bộ khách hàng đã sử dụng dịch vụ bảo hành."

        th_da_1_d = "\\True Dữ liệu thu được từ câu hỏi đánh giá mức độ hài lòng (Rất hài lòng, Hài lòng, Bình thường, Không hài lòng) là dữ liệu không là số, có sắp thứ tự"
        th_da_1_s = "Dữ liệu thu được từ câu hỏi đánh giá mức độ hài lòng (Rất hài lòng, Hài lòng, Bình thường, Không hài lòng) là dãy số liệu"
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = "Các mức độ hài lòng biểu thị bằng từ ngữ và có thứ bậc giảm dần từ Rất hài lòng đến Không hài lòng nên thuộc loại không là số, có sắp thứ tự."

        vd_da_1_d = "\\True Phương án $2$ không đảm bảo tính đại diện vì bỏ qua khách hàng mua các mặt hàng khác hoặc khách hàng ở phân khúc giá thấp hơn"
        vd_da_1_s = "Phương án $2$ đảm bảo tính đại diện tốt hơn Phương án $1$ vì nhóm khách hàng mua sản phẩm đắt tiền thường có yêu cầu khắt khe hơn"
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = "Phương án $2$ chỉ khảo sát một nhóm nhỏ khách hàng mua tivi cao cấp (thậm chí có thể chưa từng sử dụng dịch vụ bảo hành) nên mẫu bị thiên lệch nghiêm trọng."

        vdc_da_1_d = "\\True Phương án $1$ hợp lý hơn vì bao quát được sự đa dạng của các nhóm khách hàng đã trực tiếp trải nghiệm dịch vụ bảo hành"
        vdc_da_1_s = "Cả hai phương án đều không thể sử dụng vì muốn khảo sát thì bắt buộc phải hỏi $100\\%$ khách hàng toàn quốc"
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = "Phương án $1$ hướng đúng vào tập đối tượng mục tiêu (đã dùng dịch vụ bảo hành) và lấy mẫu rải đều ở các nhóm sản phẩm nên đảm bảo tính đại diện cao."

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
