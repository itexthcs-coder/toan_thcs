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


def bt_dang18_p2_b1_c5_ds7(self):
    # Dạng 18 (Thực tế): Phân loại dữ liệu và tính khách quan trên ứng dụng giao đồ ăn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        order_id = random.randint(10000, 99999)
        delivery_min = random.randint(18, 35)
        voucher = random.choice([40, 50, 60])

        noidungcauhoi = (
            "Một ứng dụng giao đồ ăn trực tuyến ghi nhận dữ liệu về mỗi đơn hàng hoàn thành trong bảng sau:\\\\"
            "\\begin{center}"
            "\\begin{tabular}{|l|l|}"
            "\\hline\n"
            "\\textbf{Thông tin đơn hàng} & \\textbf{Giá trị ghi nhận} \\\\"
            "\\hline\n"
            "Mã đơn hàng & $\\text{VN}%s$ \\\\"
            "\\hline\n"
            "Thời gian giao hàng thực tế & $%s$ phút \\\\"
            "\\hline\n"
            "Đánh giá của khách hàng về tài xế & Từ $1$ sao đến $5$ sao \\\\"
            "\\hline\n"
            "Phương thức thanh toán & Tiền mặt, Ví điện tử, Thẻ ngân hàng \\\\"
            "\\hline\n"
            "\\end{tabular}"
            "\\end{center}"
            "Xét tính đúng sai của các phát biểu sau:"
            % (order_id, delivery_min)
        )

        nb_da_1_d = "\\True Thời gian giao hàng thực tế ($%s$ phút) là dữ liệu định lượng, giúp tính toán thời gian giao hàng trung bình" % delivery_min
        nb_da_1_s = "Thời gian giao hàng thực tế ($%s$ phút) là dữ liệu định tính" % delivery_min
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = "Thời gian giao hàng đo bằng đơn vị phút ($%s$ phút) là con số đo lường định lượng nên thuộc loại dữ liệu số liệu." % delivery_min

        th_da_1_d = "\\True Phương thức thanh toán là dữ liệu không là số và không có sự phân chia thứ bậc cao thấp"
        th_da_1_s = "Phương thức thanh toán là dữ liệu không là số nhưng có thể sắp xếp theo thứ tự tăng dần"
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = "Các hình thức Tiền mặt, Ví điện tử, Thẻ ngân hàng là tên gọi các phương thức ngang hàng nhau nên thuộc dữ liệu không là số, không sắp thứ tự."

        vd_da_1_d = "\\True Đánh giá từ $1$ sao đến $5$ sao thể hiện mức độ hài lòng tăng dần theo thứ tự từ thấp đến cao"
        vd_da_1_s = "Đánh giá từ $1$ sao đến $5$ sao là dữ liệu không là số và hoàn toàn không thể sắp xếp thứ tự"
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = "Thang đánh giá từ $1$ sao đến $5$ sao phản ánh mức độ chất lượng dịch vụ tăng dần từ kém nhất ($1$ sao) đến tốt nhất ($5$ sao)."

        vdc_da_1_d = "\\True Nếu ứng dụng chỉ lấy ý kiến đánh giá của những khách hàng được tặng mã giảm giá $%s\\%%$ để quảng cáo cho toàn bộ người dùng thì kết luận này không đảm bảo tính đại diện" % voucher
        vdc_da_1_s = "Nếu ứng dụng chỉ lấy ý kiến đánh giá của những khách hàng được tặng mã giảm giá $%s\\%%$ để quảng cáo cho toàn bộ người dùng thì kết luận này đảm bảo tính đại diện cao" % voucher
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = "Khách hàng nhận ưu đãi giảm giá lớn ($%s\\%%$) thường có tâm lý hài lòng hơn bình thường, không đại diện cho nhóm khách hàng trả nguyên giá." % voucher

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
